# Redis кластер

Документация по настройке Redis кластеров через deployment nodes в Structurizr.

## Технология

- `technology`: `"redis"` или `"yandex_mdb_redis_cluster"`

## Обязательные properties

```json
{
  "name": "my-redis",
  "environment": "Production",
  "technology": "redis",
  "properties": {
    "network_id": "enp56ve1bubg4m40h0r7",
    "subnet_id": "e9b78r22kijicpqo8fqp",
    "redis_password": "secure-password"
  }
}
```

## Полный список properties для Redis

| Property | Тип | Обязательное | По умолчанию | Описание |
|----------|-----|--------------|--------------|----------|
| `cluster_name` | string | Нет | `name` из deploymentNode | Имя кластера |
| `environment` | string | Нет | `PRODUCTION` | Окружение (PRODUCTION, PRESTABLE) |
| `network_id` | string | **Да** | - | ID сети VPC |
| `subnet_id` | string | **Да** | - | ID подсети |
| `redis_version` | string | Нет | `""` (пустая строка) | Версия Redis (7.2, Valkey 8.0, или пусто для дефолтной) |
| `redis_password` | string | **Да** | - | Пароль для доступа к Redis |
| `maxmemory_policy` | string | Нет | `ALLKEYS_LRU` | Политика управления памятью |
| `resource_preset_id` | string | Нет | `hm1.nano` | Пресет ресурсов (hm1.nano, hm1.micro и т.д.) |
| `disk_type_id` | string | Нет | `network-ssd` | Тип диска (network-ssd, network-hdd) |
| `disk_size` | number | Нет | `16` | Размер диска в GB |
| `labels` | object | Нет | `{}` | Метки ресурсов |

## Пример в Structurizr DSL

```dsl
deploymentEnvironment "Production" {
    deploymentNode "my-redis" {
        technology "redis"
        containerInstance my_system.srv1
        properties {
            network_id          enp56ve1bubg4m40h0r7
            subnet_id           e9b78r22kijicpqo8fqp
            redis_version       8.0-valkey
            redis_password      secure-password
            maxmemory_policy    ALLKEYS_LRU
            resource_preset_id  hm1.nano
            disk_type_id        network-ssd
            disk_size           16
        }
    }
}
```

## Пример в JSON

```json
{
  "deploymentNodes": [{
    "name": "my-redis",
    "environment": "Production",
    "technology": "redis",
    "properties": {
      "cluster_name": "my-redis-cluster",
      "network_id": "enp56ve1bubg4m40h0r7",
      "subnet_id": "e9b78r22kijicpqo8fqp",
      "redis_version": "8.0-valkey",
      "redis_password": "secure-password",
      "maxmemory_policy": "ALLKEYS_LRU",
      "resource_preset_id": "hm1.nano",
      "disk_type_id": "network-ssd",
      "disk_size": "16"
    }
  }]
}
```

