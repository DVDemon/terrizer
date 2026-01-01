# Kafka кластер

Документация по настройке Kafka кластеров через deployment nodes в Structurizr.

## Технология

- `technology`: `"kafka"` или `"yandex_mdb_kafka_cluster"`

## Обязательные properties

```json
{
  "name": "my-kafka",
  "environment": "Production",
  "technology": "kafka",
  "properties": {
    "network_id": "enp56ve1bubg4m40h0r7"
  }
}
```

## Полный список properties для Kafka

| Property | Тип | Обязательное | По умолчанию | Описание |
|----------|-----|--------------|--------------|----------|
| `cluster_name` | string | Нет | `name` из deploymentNode | Имя кластера |
| `environment` | string | Нет | `PRODUCTION` | Окружение (PRODUCTION, PRESTABLE) |
| `network_id` | string | **Да** | - | ID сети VPC |
| `kafka_version` | string | Нет | `3.5` | Версия Kafka |
| `brokers_count` | number | Нет | `1` | Количество брокеров |
| `zones` | array | Нет | `["ru-central1-a"]` | Список зон доступности |
| `assign_public_ip` | boolean | Нет | `false` | Назначить публичные IP адреса |
| `rest_api_enabled` | boolean | Нет | `false` | Включить REST API |
| `kafka_ui_enabled` | boolean | Нет | `false` | Включить Kafka UI |
| `kafka_resource_preset_id` | string | Нет | `s2.micro` | Пресет ресурсов для Kafka |
| `kafka_disk_type_id` | string | Нет | `network-ssd` | Тип диска для Kafka |
| `kafka_disk_size` | number | Нет | `20` | Размер диска Kafka в GB |
| `zookeeper_resource_preset_id` | string | Нет | `s2.micro` | Пресет ресурсов для ZooKeeper |
| `zookeeper_disk_type_id` | string | Нет | `network-ssd` | Тип диска для ZooKeeper |
| `zookeeper_disk_size` | number | Нет | `10` | Размер диска ZooKeeper в GB |
| `log_retention_ms` | number | Нет | `604800000` (7 дней) | Время хранения логов в миллисекундах |
| `num_partitions` | number | Нет | `3` | Количество партиций по умолчанию |
| `users` | array | Нет | `[]` | Список пользователей с правами доступа (см. пример ниже) |
| `labels` | object | Нет | `{}` | Метки ресурсов |

## Сложные свойства

### users (список пользователей)

**Формат JSON (строка):**
```json
{
  "users": "[{\"name\": \"producer-application\", \"password\": \"password\", \"permissions\": [{\"topic_name\": \"input\", \"role\": \"ACCESS_ROLE_PRODUCER\", \"allow_hosts\": [\"host1.db.yandex.net\"]}]}, {\"name\": \"worker\", \"password\": \"password\", \"permissions\": [{\"topic_name\": \"input\", \"role\": \"ACCESS_ROLE_CONSUMER\"}, {\"topic_name\": \"output\", \"role\": \"ACCESS_ROLE_PRODUCER\"}]}]"
}
```

**Поддерживаемые поля в user:**
- `name` (string, обязательное) - имя пользователя
- `password` (string, обязательное) - пароль пользователя
- `permissions` (array, опционально) - список разрешений

**Поддерживаемые поля в permission:**
- `topic_name` (string, обязательное) - имя топика
- `role` (string, обязательное) - роль доступа (`ACCESS_ROLE_PRODUCER`, `ACCESS_ROLE_CONSUMER`, `ACCESS_ROLE_CONSUMER_GROUP`)
- `allow_hosts` (array, опционально) - список разрешенных хостов

### zones (список зон доступности)

**Формат JSON (строка):**
```json
{
  "zones": "[ru-central1-a, ru-central1-b]"
}
```

**Или в DSL:**
```dsl
zones "[ru-central1-a, ru-central1-b]"
```

## Пример в Structurizr DSL

```dsl
deploymentEnvironment "Production" {
    deploymentNode "my-kafka" {
        technology "kafka"
        containerInstance my_system.srv1
        properties {
            network_id                enp56ve1bubg4m40h0r7
            kafka_version             3.6
            brokers_count             1
            zones                     "[ru-central1-a]"
            assign_public_ip          true
            rest_api_enabled          true
            kafka_ui_enabled          true
            kafka_resource_preset_id  s2.micro
            kafka_disk_type_id        network-ssd
            kafka_disk_size           100
            zookeeper_disk_size       10
            log_retention_ms          604800000
            num_partitions            3
            users                     "[{\"name\": \"producer-application\", \"password\": \"password\", \"permissions\": [{\"topic_name\": \"input\", \"role\": \"ACCESS_ROLE_PRODUCER\"}]}]"
        }
    }
}
```

## Пример в JSON

```json
{
  "deploymentNodes": [{
    "name": "my-kafka",
    "environment": "Production",
    "technology": "kafka",
    "properties": {
      "cluster_name": "my-kafka-cluster",
      "network_id": "enp56ve1bubg4m40h0r7",
      "kafka_version": "3.6",
      "brokers_count": "1",
      "zones": "[ru-central1-a]",
      "assign_public_ip": "true",
      "rest_api_enabled": "true",
      "kafka_ui_enabled": "true",
      "kafka_resource_preset_id": "s2.micro",
      "kafka_disk_type_id": "network-ssd",
      "kafka_disk_size": "100",
      "zookeeper_disk_size": "10",
      "log_retention_ms": "604800000",
      "num_partitions": "3",
      "users": "[{\"name\": \"producer-application\", \"password\": \"password\", \"permissions\": [{\"topic_name\": \"input\", \"role\": \"ACCESS_ROLE_PRODUCER\"}]}]"
    }
  }]
}
```

