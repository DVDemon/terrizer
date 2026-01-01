"""Модуль для генерации Terraform файлов."""

import os
from pathlib import Path
from typing import Dict, Any, List
from template_loader import render_template
from parser import (
    normalize_technology, 
    extract_vm_properties, 
    extract_postgresql_properties, 
    extract_redis_properties,
    extract_mongodb_properties,
    extract_s3_properties,
    extract_kafka_properties
)


# Словарь дефолтных значений для переменных Terraform
DEFAULT_VARIABLES = {
    # Общие переменные
    'zone': 'ru-central1-a',
    'labels': {},
    
    # VM переменные
    'vm_name': 'my-vm',
    'platform_id': 'standard-v1',
    'cores': 2,
    'memory': 4,
    'image_id': 'fd80mrhj8fl2oe87o4e1',  # Ubuntu 22.04 LTS
    'disk_size': 20,
    'disk_type': 'network-ssd',
    'enable_nat': True,
    'ssh_user': 'ubuntu',
    
    # PostgreSQL переменные
    'cluster_name': 'postgresql-cluster',
    'cluster_description': None,
    'environment': 'PRODUCTION',
    'postgresql_version': '15',
    'resource_preset_id': 's2.micro',
    'disk_type_id': 'network-ssd',
    'database_name': 'mydb',
    'database_user': 'myuser',
    'postgresql_config': None,
    'pooler_config': None,
    'deletion_protection': False,
    'security_groups_ids_list': [],
    'dns_zone_id': None,
    'dns_zone_name': None,
    'restore_parameters': None,
    
    # Redis переменные
    'redis_cluster_name': 'redis-cluster',
    'redis_version': '',
    'maxmemory_policy': 'ALLKEYS_LRU',
    'redis_resource_preset_id': 'hm1.nano',
    'redis_disk_size': 16,
    
    # MongoDB переменные
    'mongodb_cluster_name': 'mongodb-cluster',
    'mongodb_version': '6.0',
    'mongodb_database_name': 'mydb',
    'mongodb_database_user': 'myuser',
    'mongodb_user_roles': ['readWrite'],
    'mongodb_resource_preset_id': 's2.micro',
    'mongodb_disk_size': 20,
    
    # S3 переменные
    'bucket_name': 'my-bucket',
    'sse_algorithm': 'AES256',
    'allow_public_read': False,
    'allow_public_list': False,
    'versioning_enabled': False,
    
    # Kafka переменные
    'kafka_cluster_name': 'kafka-cluster',
    'kafka_version': '3.5',
    'brokers_count': 1,
    'kafka_zones': ['ru-central1-a'],
    'assign_public_ip': False,
    'rest_api_enabled': False,
    'kafka_ui_enabled': False,
    'kafka_resource_preset_id': 's2.micro',
    'kafka_disk_size': 20,
    'zookeeper_resource_preset_id': 's2.micro',
    'zookeeper_disk_size': 10,
    'log_retention_ms': 604800000,
    'num_partitions': 3
}


def ensure_output_dir(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)


def generate_terraform_files(
    deployment_nodes: List[Dict[str, Any]],
    env_vars: Dict[str, str],
    output_dir: Path
) -> None:
    ensure_output_dir(output_dir)
    
    # Группируем nodes по типам ресурсов
    vm_nodes = []
    postgresql_nodes = []
    redis_nodes = []
    mongodb_nodes = []
    s3_nodes = []
    kafka_nodes = []
    
    for node in deployment_nodes:
        technology = node.get('technology', '')
        normalized_tech = normalize_technology(technology)
        if normalized_tech == 'yandex_compute_instance':
            vm_nodes.append(node)
        elif normalized_tech == 'yandex_mdb_postgresql_cluster':
            postgresql_nodes.append(node)
        elif normalized_tech == 'yandex_mdb_redis_cluster':
            redis_nodes.append(node)
        elif normalized_tech == 'yandex_mdb_mongodb_cluster':
            mongodb_nodes.append(node)
        elif normalized_tech == 'yandex_storage_bucket':
            s3_nodes.append(node)
        elif normalized_tech == 'yandex_mdb_kafka_cluster':
            kafka_nodes.append(node)
    
    if not vm_nodes and not postgresql_nodes and not redis_nodes and not mongodb_nodes and not s3_nodes and not kafka_nodes:
        raise ValueError("Не найдено deployment nodes с поддерживаемыми технологиями")
    
    # Извлекаем свойства для всех VM
    vm_list = []
    for idx, vm_node in enumerate(vm_nodes):
        vm_props = extract_vm_properties(vm_node)
        # Добавляем уникальный идентификатор для ресурса Terraform
        vm_name_safe = vm_props['vm_name'].replace('-', '_').replace('.', '_')
        # Используем ID из deployment node или индекс для уникальности
        node_id = vm_node.get('id', str(idx))
        # Создаем уникальное имя ресурса
        resource_name = f"{vm_name_safe}_{node_id}".replace('-', '_')
        vm_props['resource_name'] = resource_name
        vm_list.append(vm_props)
    
    # Извлекаем свойства для всех PostgreSQL кластеров
    postgresql_list = []
    postgresql_common_data = {
        'hosts': [],
        'databases': [],
        'owners': [],
        'users': [],
        'postgresql_config': None,
        'pooler_config': None,
        'security_groups_ids_list': [],
        'labels': {},
        'restore_parameters': None,
        'dns_zone_id': None,
        'dns_zone_name': None
    }
    
    for idx, pg_node in enumerate(postgresql_nodes):
        pg_props = extract_postgresql_properties(pg_node)
        # Добавляем уникальный идентификатор для ресурса Terraform
        cluster_name_safe = pg_props['cluster_name'].replace('-', '_').replace('.', '_')
        # Используем ID из deployment node или индекс для уникальности
        node_id = pg_node.get('id', str(idx))
        # Создаем уникальное имя ресурса
        resource_name = f"{cluster_name_safe}_{node_id}".replace('-', '_')
        pg_props['resource_name'] = resource_name
        postgresql_list.append(pg_props)
        
        # Собираем общие данные (берем из первого кластера, если несколько)
        if idx == 0:
            postgresql_common_data['hosts'] = pg_props.get('hosts', [])
            postgresql_common_data['databases'] = pg_props.get('databases', [])
            postgresql_common_data['owners'] = pg_props.get('owners', [])
            postgresql_common_data['users'] = pg_props.get('users', [])
            postgresql_common_data['postgresql_config'] = pg_props.get('postgresql_config')
            postgresql_common_data['pooler_config'] = pg_props.get('pooler_config')
            postgresql_common_data['security_groups_ids_list'] = pg_props.get('security_groups_ids_list', [])
            postgresql_common_data['labels'] = pg_props.get('labels', {})
            postgresql_common_data['restore_parameters'] = pg_props.get('restore_parameters')
            postgresql_common_data['dns_zone_id'] = pg_props.get('dns_zone_id')
            postgresql_common_data['dns_zone_name'] = pg_props.get('dns_zone_name')
    
    # Извлекаем свойства для всех Redis кластеров
    redis_list = []
    for idx, redis_node in enumerate(redis_nodes):
        redis_props = extract_redis_properties(redis_node)
        # Добавляем уникальный идентификатор для ресурса Terraform
        cluster_name_safe = redis_props['cluster_name'].replace('-', '_').replace('.', '_')
        # Используем ID из deployment node или индекс для уникальности
        node_id = redis_node.get('id', str(idx))
        # Создаем уникальное имя ресурса
        resource_name = f"{cluster_name_safe}_{node_id}".replace('-', '_')
        redis_props['resource_name'] = resource_name
        redis_list.append(redis_props)
    
    # Извлекаем свойства для всех MongoDB кластеров
    mongodb_list = []
    for idx, mongodb_node in enumerate(mongodb_nodes):
        mongodb_props = extract_mongodb_properties(mongodb_node)
        # Добавляем уникальный идентификатор для ресурса Terraform
        cluster_name_safe = mongodb_props['cluster_name'].replace('-', '_').replace('.', '_')
        # Используем ID из deployment node или индекс для уникальности
        node_id = mongodb_node.get('id', str(idx))
        # Создаем уникальное имя ресурса
        resource_name = f"{cluster_name_safe}_{node_id}".replace('-', '_')
        mongodb_props['resource_name'] = resource_name
        mongodb_list.append(mongodb_props)
    
    # Извлекаем свойства для всех S3 бакетов
    s3_list = []
    for idx, s3_node in enumerate(s3_nodes):
        s3_props = extract_s3_properties(s3_node)
        # Добавляем уникальный идентификатор для ресурса Terraform
        bucket_name_safe = s3_props['bucket_name'].replace('-', '_').replace('.', '_')
        # Используем ID из deployment node или индекс для уникальности
        node_id = s3_node.get('id', str(idx))
        # Создаем уникальное имя ресурса
        resource_name = f"{bucket_name_safe}_{node_id}".replace('-', '_')
        s3_props['resource_name'] = resource_name
        s3_list.append(s3_props)
    
    # Извлекаем свойства для всех Kafka кластеров
    kafka_list = []
    for idx, kafka_node in enumerate(kafka_nodes):
        kafka_props = extract_kafka_properties(kafka_node)
        # Добавляем уникальный идентификатор для ресурса Terraform
        cluster_name_safe = kafka_props['cluster_name'].replace('-', '_').replace('.', '_')
        # Используем ID из deployment node или индекс для уникальности
        node_id = kafka_node.get('id', str(idx))
        # Создаем уникальное имя ресурса
        resource_name = f"{cluster_name_safe}_{node_id}".replace('-', '_')
        kafka_props['resource_name'] = resource_name
        kafka_list.append(kafka_props)
    
    # Подготавливаем контекст для шаблонов
    context = {
        'yandex_token': env_vars.get('yandex_token', ''),
        'cloud_id': env_vars.get('cloud_id', ''),
        'folder_id': env_vars.get('folder_id', ''),
        'zone': env_vars.get('zone', DEFAULT_VARIABLES['zone']),
        'vm_list': vm_list,
        'vm_count': len(vm_list),
        'postgresql_list': postgresql_list,
        'postgresql_count': len(postgresql_list),
        'postgresql_common_data': postgresql_common_data if postgresql_list else {},
        'redis_list': redis_list,
        'redis_count': len(redis_list),
        'mongodb_list': mongodb_list,
        'mongodb_count': len(mongodb_list),
        's3_list': s3_list,
        's3_count': len(s3_list),
        'kafka_list': kafka_list,
        'kafka_count': len(kafka_list),
        'default_variables': DEFAULT_VARIABLES
    }
    
    # Генерируем файлы
    files_to_generate = [
        ('main.tf.j2', 'main.tf'),
        ('variables.tf.j2', 'variables.tf'),
        ('outputs.tf.j2', 'outputs.tf'),
        ('terraform.tfvars.j2', 'terraform.tfvars'),
    ]
    
    for template_name, output_filename in files_to_generate:
        content = render_template(template_name, context)
        output_path = output_dir / output_filename
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Создан файл: {output_path}")

