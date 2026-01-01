# MongoDB кластер

Документация по настройке MongoDB кластеров через deployment nodes в Structurizr.

## Технология

- `technology`: `"mongodb"`, `"mongo"` или `"yandex_mdb_mongodb_cluster"`

## Обязательные properties

```json
{
  "name": "my-mongodb",
  "environment": "Production",
  "technology": "mongodb",
  "properties": {
    "network_id": "enp56ve1bubg4m40h0r7",
    "subnet_id": "e9b78r22kijicpqo8fqp",
    "database_password": "secure-password"
  }
}
```

## Полный список properties для MongoDB

| Property | Тип | Обязательное | По умолчанию | Описание |
|----------|-----|--------------|--------------|----------|
| `cluster_name` | string | Нет | `name` из deploymentNode | Имя кластера |
| `environment` | string | Нет | `PRODUCTION` | Окружение (PRODUCTION, PRESTABLE) |
| `network_id` | string | **Да** | - | ID сети VPC |
| `subnet_id` | string | **Да** | - | ID подсети |
| `mongodb_version` | string | Нет | `6.0` | Версия MongoDB |
| `database_name` | string | Нет | `mydb` | Имя базы данных |
| `database_user` | string | Нет | `myuser` | Имя пользователя |
| `database_password` | string | **Да** | - | Пароль пользователя |
| `user_roles` | array | Нет | `["readWrite"]` | Роли пользователя |
| `resource_preset_id` | string | Нет | `s2.micro` | Пресет ресурсов |
| `disk_type_id` | string | Нет | `network-ssd` | Тип диска (network-ssd, network-hdd) |
| `disk_size` | number | Нет | `20` | Размер диска в GB |
| `labels` | object | Нет | `{}` | Метки ресурсов |

## Пример в Structurizr DSL

```dsl
deploymentEnvironment "Production" {
    deploymentNode "my-mongodb" {
        technology "mongodb"
        containerInstance my_system.srv1
        properties {
            network_id          enp56ve1bubg4m40h0r7
            subnet_id           e9b78r22kijicpqo8fqp
            mongodb_version     8.0
            database_name       test_db
            database_user       test_user
            database_password   test_password
            user_roles          "[readWrite, mdbDbAdmin]"
            resource_preset_id  s2.micro
            disk_type_id        network-ssd
            disk_size           100
        }
    }
}
```

## Пример в JSON

```json
{
  "deploymentNodes": [{
    "name": "my-mongodb",
    "environment": "Production",
    "technology": "mongodb",
    "properties": {
      "cluster_name": "my-mongodb-cluster",
      "network_id": "enp56ve1bubg4m40h0r7",
      "subnet_id": "e9b78r22kijicpqo8fqp",
      "mongodb_version": "8.0",
      "database_name": "test_db",
      "database_user": "test_user",
      "database_password": "test_password",
      "user_roles": "[\"readWrite\", \"mdbDbAdmin\"]",
      "resource_preset_id": "s2.micro",
      "disk_type_id": "network-ssd",
      "disk_size": "100"
    }
  }]
}
```

