"""Модуль для парсинга Structurizr JSON файлов."""

import json
from typing import Dict, List, Any, Optional


def load_workspace(file_path: str) -> Dict[str, Any]:
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_deployment_nodes(workspace: Dict[str, Any], environment: Optional[str] = None) -> List[Dict[str, Any]]:    
    if 'model' not in workspace:
        return []
    
    model = workspace['model']
    if 'deploymentNodes' not in model:
        return []
    
    def get_deployment_notes_with_child(deployment_nodes: List[Dict[str, Any]] = None,environment: Optional[str] = None) -> List[Dict[str, Any]]:
        result_nodes = []
        for deployment_node in deployment_nodes:
            if environment and deployment_node.get('environment') != environment:
                continue
            to_add = get_deployment_notes_with_child(deployment_node.get('children', []), environment)

            if len(to_add) == 0:
                result_nodes.append(deployment_node)
            else:
                result_nodes.extend(to_add)

        return result_nodes

    deployment_nodes = get_deployment_notes_with_child(model['deploymentNodes'], environment)


    print(f"Deployment nodes count: {len(deployment_nodes)}")
    for node in deployment_nodes:
        print(f"Node: {node['name']}")

    return deployment_nodes

def normalize_technology(technology: str) -> str:
    tech_mapping = {
        'vm': 'yandex_compute_instance',
        'yandex_compute_instance': 'yandex_compute_instance',
        'postgresql': 'yandex_mdb_postgresql_cluster',
        'yandex_mdb_postgresql_cluster': 'yandex_mdb_postgresql_cluster',
        'postgres': 'yandex_mdb_postgresql_cluster',
        'redis': 'yandex_mdb_redis_cluster',
        'yandex_mdb_redis_cluster': 'yandex_mdb_redis_cluster',
        'mongodb': 'yandex_mdb_mongodb_cluster',
        'yandex_mdb_mongodb_cluster': 'yandex_mdb_mongodb_cluster',
        'mongo': 'yandex_mdb_mongodb_cluster',
        's3': 'yandex_storage_bucket',
        'yandex_storage_bucket': 'yandex_storage_bucket',
        'object_storage': 'yandex_storage_bucket',
        'object-storage': 'yandex_storage_bucket',
        'kafka': 'yandex_mdb_kafka_cluster',
        'yandex_mdb_kafka_cluster': 'yandex_mdb_kafka_cluster',
    }
    
    return tech_mapping.get(technology.lower(), technology.lower())


def extract_vm_properties(deployment_node: Dict[str, Any]) -> Dict[str, Any]:
    properties = deployment_node.get('properties', {})
    
    # Извлекаем свойства, преобразуя типы где необходимо
    vm_props = {
        'vm_name': properties.get('vm_name', deployment_node.get('name', 'my-vm')),
        'platform_id': properties.get('platform_id', 'standard-v1'),
        'cores': int(properties.get('cores', 2)),
        'memory': int(properties.get('memory', 4)),
        'image_id': properties.get('image_id', 'fd80mrhj8fl2oe87o4e1'),
        'disk_size': int(properties.get('disk_size', 20)),
        'disk_type': properties.get('disk_type', 'network-ssd'),
        'subnet_id': properties.get('subnet_id', ''),
        'enable_nat': properties.get('enable_nat', 'true').lower() == 'true',
        'ssh_user': properties.get('ssh_user', 'ubuntu'),
        'ssh_public_key': properties.get('ssh_public_key', ''),
        'labels': {},  # Можно расширить для поддержки labels
    }
    
    return vm_props


def extract_postgresql_properties(deployment_node: Dict[str, Any]) -> Dict[str, Any]:
    properties = deployment_node.get('properties', {})
    
    # Извлекаем свойства PostgreSQL, преобразуя типы где необходимо
    postgresql_props = {
        'cluster_name': properties.get('cluster_name', deployment_node.get('name', 'postgresql-cluster')),
        'cluster_description': properties.get('cluster_description', None),
        'environment': properties.get('environment', 'PRODUCTION'),
        'network_id': properties.get('network_id', ''),
        'postgresql_version': properties.get('postgresql_version', '15'),
        'resource_preset_id': properties.get('resource_preset_id', 's2.micro'),
        'disk_type_id': properties.get('disk_type_id', 'network-ssd'),
        'disk_size': int(properties.get('disk_size', 20)),
        'postgresql_config': properties.get('postgresql_config', None),
        'pooler_config': properties.get('pooler_config', None),
        'deletion_protection': properties.get('deletion_protection', 'false').lower() == 'true',
        'security_groups_ids_list': properties.get('security_groups_ids_list', []),
        'dns_zone_id': properties.get('dns_zone_id', None),
        'dns_zone_name': properties.get('dns_zone_name', None),
        'restore_parameters': properties.get('restore_parameters', None),
        'labels': properties.get('labels', {}),
    }
    
    # Парсим hosts - может быть список или одиночное значение
    hosts = properties.get('hosts', [])
    if not hosts:
        # Если hosts не указан, создаем из subnet_id и zone
        zone = properties.get('zone', 'ru-central1-a')
        subnet_id = properties.get('subnet_id', '')
        if subnet_id:
            hosts = [{
                'name': f"{postgresql_props['cluster_name']}-host-1",
                'zone': zone,
                'subnet_id': subnet_id
            }]
    elif isinstance(hosts, str):
        # Если hosts - строка (JSON), парсим её
        try:
            hosts = json.loads(hosts)
        except:
            hosts = []
    postgresql_props['hosts'] = hosts if isinstance(hosts, list) else []
    
    # Парсим databases
    databases = properties.get('databases', [])
    if isinstance(databases, str):
        try:
            databases = json.loads(databases)
        except:
            databases = []
    elif not databases:
        # Если databases не указан, создаем из database_name и database_user
        database_name = properties.get('database_name', 'mydb')
        database_user = properties.get('database_user', 'myuser')
        if database_name and database_user:
            databases = [{
                'name': database_name,
                'owner': database_user
            }]
    postgresql_props['databases'] = databases if isinstance(databases, list) else []
    
    # Парсим owners
    owners = properties.get('owners', [])
    if isinstance(owners, str):
        try:
            owners = json.loads(owners)
        except:
            owners = []
    elif not owners:
        # Если owners не указан, создаем из database_user и database_password
        database_user = properties.get('database_user', 'myuser')
        database_password = properties.get('database_password', None)
        if database_user:
            owners = [{
                'name': database_user,
                'password': database_password
            }]
    postgresql_props['owners'] = owners if isinstance(owners, list) else []
    
    # Парсим users
    users = properties.get('users', [])
    if isinstance(users, str):
        try:
            users = json.loads(users)
        except:
            users = []
    postgresql_props['users'] = users if isinstance(users, list) else []
    
    return postgresql_props


def extract_mongodb_properties(deployment_node: Dict[str, Any]) -> Dict[str, Any]:
    properties = deployment_node.get('properties', {})
    
    # Извлекаем свойства MongoDB, преобразуя типы где необходимо
    mongodb_props = {
        'cluster_name': properties.get('cluster_name', deployment_node.get('name', 'mongodb-cluster')),
        'environment': properties.get('environment', 'PRODUCTION'),
        'network_id': properties.get('network_id', ''),
        'subnet_id': properties.get('subnet_id', ''),
        'mongodb_version': properties.get('mongodb_version', '6.0'),
        'database_name': properties.get('database_name', 'mydb'),
        'database_user': properties.get('database_user', 'myuser'),
        'database_password': properties.get('database_password', ''),
        'user_roles': properties.get('user_roles', ['readWrite']),
        'resource_preset_id': properties.get('resource_preset_id', 's2.micro'),
        'disk_type_id': properties.get('disk_type_id', 'network-ssd'),
        'disk_size': int(properties.get('disk_size', 20)),
        'labels': properties.get('labels', {}),
    }
    
    # Парсим user_roles если это строка
    if isinstance(mongodb_props['user_roles'], str):
        try:
            # Сначала пытаемся распарсить как JSON
            mongodb_props['user_roles'] = json.loads(mongodb_props['user_roles'])
        except:
            # Если не JSON, пытаемся обработать формат [item1, item2] без кавычек
            roles_str = mongodb_props['user_roles'].strip()
            if roles_str.startswith('[') and roles_str.endswith(']'):
                # Убираем квадратные скобки и разбиваем по запятым
                roles_str = roles_str[1:-1].strip()
                if roles_str:
                    # Разбиваем по запятым и очищаем от пробелов
                    roles = [role.strip() for role in roles_str.split(',')]
                    mongodb_props['user_roles'] = roles
                else:
                    mongodb_props['user_roles'] = ['readWrite']
            else:
                # Если это не массив, пытаемся как одно значение
                mongodb_props['user_roles'] = [roles_str] if roles_str else ['readWrite']
    elif not isinstance(mongodb_props['user_roles'], list):
        mongodb_props['user_roles'] = ['readWrite']
    
    return mongodb_props


def extract_s3_properties(deployment_node: Dict[str, Any]) -> Dict[str, Any]:
    properties = deployment_node.get('properties', {})
    
    # Извлекаем свойства S3, преобразуя типы где необходимо
    s3_props = {
        'bucket_name': properties.get('bucket_name', deployment_node.get('name', 'my-bucket')),
        'access_key_id': properties.get('access_key_id', ''),
        'secret_access_key': properties.get('secret_access_key', ''),
        'max_size': properties.get('max_size', None),
        'folder_id': properties.get('folder_id', None),
        'default_storage_class': properties.get('default_storage_class', None),
        'versioning_enabled': properties.get('versioning_enabled', 'false').lower() == 'true',
        'kms_key_id': properties.get('kms_key_id', None),
        'sse_algorithm': properties.get('sse_algorithm', 'AES256'),
        'allow_public_read': properties.get('allow_public_read', 'false').lower() == 'true',
        'allow_public_list': properties.get('allow_public_list', 'false').lower() == 'true',
        'website_index_document': properties.get('website_index_document', None),
        'website_error_document': properties.get('website_error_document', None),
        'logging_target_bucket': properties.get('logging_target_bucket', None),
        'logging_target_prefix': properties.get('logging_target_prefix', None),
        'https_certificate_id': properties.get('https_certificate_id', None),
        'tags': properties.get('tags', {}),
        'lifecycle_rules': properties.get('lifecycle_rules', []),
        'cors_rules': properties.get('cors_rules', []),
    }
    
    # Парсим lifecycle_rules если это строка
    if isinstance(s3_props['lifecycle_rules'], str):
        try:
            s3_props['lifecycle_rules'] = json.loads(s3_props['lifecycle_rules'])
        except:
            s3_props['lifecycle_rules'] = []
    elif not isinstance(s3_props['lifecycle_rules'], list):
        s3_props['lifecycle_rules'] = []
    
    # Парсим cors_rules если это строка
    if isinstance(s3_props['cors_rules'], str):
        try:
            s3_props['cors_rules'] = json.loads(s3_props['cors_rules'])
        except:
            s3_props['cors_rules'] = []
    elif not isinstance(s3_props['cors_rules'], list):
        s3_props['cors_rules'] = []
    
    # Преобразуем max_size если указан
    if s3_props['max_size']:
        try:
            s3_props['max_size'] = int(s3_props['max_size'])
        except:
            s3_props['max_size'] = None
    
    # Преобразуем tags если это строка
    if isinstance(s3_props['tags'], str):
        try:
            s3_props['tags'] = json.loads(s3_props['tags'])
        except:
            s3_props['tags'] = {}
    elif not isinstance(s3_props['tags'], dict):
        s3_props['tags'] = {}
    
    return s3_props


def extract_kafka_properties(deployment_node: Dict[str, Any]) -> Dict[str, Any]:
    properties = deployment_node.get('properties', {})
    
    # Извлекаем свойства Kafka, преобразуя типы где необходимо
    kafka_props = {
        'cluster_name': properties.get('cluster_name', deployment_node.get('name', 'kafka-cluster')),
        'environment': properties.get('environment', 'PRODUCTION'),
        'network_id': properties.get('network_id', ''),
        'kafka_version': properties.get('kafka_version', '3.5'),
        'brokers_count': int(properties.get('brokers_count', 1)),
        'zones': properties.get('zones', ['ru-central1-a']),
        'assign_public_ip': properties.get('assign_public_ip', 'false').lower() == 'true',
        'rest_api_enabled': properties.get('rest_api_enabled', 'false').lower() == 'true',
        'kafka_ui_enabled': properties.get('kafka_ui_enabled', 'false').lower() == 'true',
        'kafka_resource_preset_id': properties.get('kafka_resource_preset_id', 's2.micro'),
        'kafka_disk_type_id': properties.get('kafka_disk_type_id', 'network-ssd'),
        'kafka_disk_size': int(properties.get('kafka_disk_size', 20)),
        'zookeeper_resource_preset_id': properties.get('zookeeper_resource_preset_id', 's2.micro'),
        'zookeeper_disk_type_id': properties.get('zookeeper_disk_type_id', 'network-ssd'),
        'zookeeper_disk_size': int(properties.get('zookeeper_disk_size', 10)),
        'log_retention_ms': properties.get('log_retention_ms', None),
        'num_partitions': properties.get('num_partitions', None),
        'users': properties.get('users', []),
        'labels': properties.get('labels', {}),
    }
    
    # Парсим zones если это строка
    if isinstance(kafka_props['zones'], str):
        try:
            kafka_props['zones'] = json.loads(kafka_props['zones'])
        except:
            # Если не JSON, пытаемся обработать формат [zone1, zone2] без кавычек
            zones_str = kafka_props['zones'].strip()
            if zones_str.startswith('[') and zones_str.endswith(']'):
                zones_str = zones_str[1:-1].strip()
                if zones_str:
                    kafka_props['zones'] = [zone.strip() for zone in zones_str.split(',')]
                else:
                    kafka_props['zones'] = ['ru-central1-a']
            else:
                kafka_props['zones'] = [zones_str] if zones_str else ['ru-central1-a']
    elif not isinstance(kafka_props['zones'], list):
        kafka_props['zones'] = ['ru-central1-a']
    
    # Преобразуем log_retention_ms если указан
    if kafka_props['log_retention_ms']:
        try:
            kafka_props['log_retention_ms'] = int(kafka_props['log_retention_ms'])
        except:
            kafka_props['log_retention_ms'] = None
    
    # Преобразуем num_partitions если указан
    if kafka_props['num_partitions']:
        try:
            kafka_props['num_partitions'] = int(kafka_props['num_partitions'])
        except:
            kafka_props['num_partitions'] = None
    
    # Парсим users если это строка
    if isinstance(kafka_props['users'], str):
        try:
            kafka_props['users'] = json.loads(kafka_props['users'])
        except:
            kafka_props['users'] = []
    elif not isinstance(kafka_props['users'], list):
        kafka_props['users'] = []
    
    return kafka_props


def extract_redis_properties(deployment_node: Dict[str, Any]) -> Dict[str, Any]:
    properties = deployment_node.get('properties', {})
    
    # Извлекаем свойства Redis, преобразуя типы где необходимо
    redis_props = {
        'cluster_name': properties.get('cluster_name', deployment_node.get('name', 'redis-cluster')),
        'environment': properties.get('environment', 'PRODUCTION'),
        'network_id': properties.get('network_id', ''),
        'subnet_id': properties.get('subnet_id', ''),
        'redis_version': properties.get('redis_version', ''),
        'redis_password': properties.get('redis_password', ''),
        'maxmemory_policy': properties.get('maxmemory_policy', 'ALLKEYS_LRU'),
        'resource_preset_id': properties.get('resource_preset_id', 'hm1.nano'),
        'disk_type_id': properties.get('disk_type_id', 'network-ssd'),
        'disk_size': int(properties.get('disk_size', 16)),
        'labels': properties.get('labels', {}),
    }
    
    return redis_props

