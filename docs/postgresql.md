# PostgreSQL кластер

Документация по настройке PostgreSQL кластеров через deployment nodes в Structurizr.

## Технология

- `technology`: `"postgresql"`, `"postgres"` или `"yandex_mdb_postgresql_cluster"`

## Обязательные properties

```json
{
  "name": "my-postgres",
  "environment": "Production",
  "technology": "postgresql",
  "properties": {
    "network_id": "enp56ve1bubg4m40h0r7",
    "subnet_id": "e9b78r22kijicpqo8fqp"
  }
}
```

## Полный список properties для PostgreSQL

| Property | Тип | Обязательное | По умолчанию | Описание |
|----------|-----|--------------|--------------|----------|
| `cluster_name` | string | Нет | `name` из deploymentNode | Имя кластера |
| `cluster_description` | string | Нет | `null` | Описание кластера |
| `environment` | string | Нет | `PRODUCTION` | Окружение (PRODUCTION, PRESTABLE) |
| `network_id` | string | **Да** | - | ID сети VPC |
| `subnet_id` | string | Нет* | - | ID подсети (используется для создания hosts, если hosts не указан) |
| `zone` | string | Нет | `ru-central1-a` | Зона доступности (для hosts) |
| `postgresql_version` | string | Нет | `15` | Версия PostgreSQL |
| `resource_preset_id` | string | Нет | `s2.micro` | Пресет ресурсов (s2.micro, s2.small) |
| `disk_type_id` | string | Нет | `network-ssd` | Тип диска (network-ssd, network-hdd) |
| `disk_size` | number | Нет | `20` | Размер диска в GB |
| `postgresql_config` | object | Нет | `null` | Конфигурация PostgreSQL |
| `pooler_config` | object | Нет | `null` | Конфигурация пулера |
| `deletion_protection` | boolean | Нет | `false` | Защита от удаления |
| `security_groups_ids_list` | array | Нет | `[]` | Список ID групп безопасности |
| `dns_zone_id` | string | Нет | `null` | ID DNS зоны для CNAME записи |
| `dns_zone_name` | string | Нет | `null` | Имя DNS записи |
| `restore_parameters` | object | Нет | `null` | Параметры восстановления из backup |
| `labels` | object | Нет | `{}` | Метки ресурсов |

## Сложные свойства

### hosts (список хостов)

Если не указан, создается автоматически из `subnet_id` и `zone`.

**Формат JSON (строка):**
```json
{
  "hosts": "[{\"name\": \"postgres-host-1\", \"zone\": \"ru-central1-a\", \"subnet_id\": \"e9b78r22kijicpqo8fqp\"}]"
}
```

**Или в DSL как JSON:**
```dsl
properties {
    hosts "[{\"name\": \"postgres-host-1\", \"zone\": \"ru-central1-a\", \"subnet_id\": \"e9b78r22kijicpqo8fqp\"}]"
}
```

### databases (список баз данных)

Если не указан, создается автоматически из `database_name` и `database_user`.

**Формат JSON (строка):**
```json
{
  "databases": "[{\"name\": \"test_db\", \"owner\": \"test_user\"}]"
}
```

**Или в DSL:**
```dsl
properties {
    databases "[{\"name\": \"test_db\", \"owner\": \"test_user\"}]"
}
```

### owners (список владельцев баз данных)

Если не указан, создается автоматически из `database_user` и `database_password`.

**Формат JSON (строка):**
```json
{
  "owners": "[{\"name\": \"test_user\", \"password\": \"test_password\"}]"
}
```

**Расширенный формат:**
```json
{
  "owners": "[{\"name\": \"test_user\", \"password\": \"test_password\", \"login\": true, \"conn_limit\": 100}]"
}
```

### users (список пользователей)

**Формат JSON (строка):**
```json
{
  "users": "[{\"name\": \"readonly_user\", \"permissions\": [\"test_db\"], \"password\": \"user_password\"}]"
}
```

## Пример в Structurizr DSL (простой)

```dsl
deploymentEnvironment "Production" {
    deploymentNode "my-postgres" {
        technology "postgresql"
        containerInstance my_system.srv1
        properties {
            network_id          enp56ve1bubg4m40h0r7
            subnet_id           e9b78r22kijicpqo8fqp
            postgresql_version  15
            resource_preset_id  s2.micro
            disk_size           100
            database_name       test_db
            database_user       test_user
            database_password   test_password
        }
    }
}
```

## Пример в Structurizr DSL (расширенный)

```dsl
deploymentEnvironment "Production" {
    deploymentNode "my-postgres" {
        technology "yandex_mdb_postgresql_cluster"
        containerInstance my_system.srv1
        properties {
            cluster_name        my-postgres-cluster
            cluster_description "Production PostgreSQL cluster"
            network_id          enp56ve1bubg4m40h0r7
            zone                ru-central1-a
            postgresql_version  15
            resource_preset_id  s2.small
            disk_type_id        network-ssd
            disk_size           100
            deletion_protection true
            
            hosts "[{\"name\": \"postgres-host-1\", \"zone\": \"ru-central1-a\", \"subnet_id\": \"e9b78r22kijicpqo8fqp\"}]"
            
            databases "[{\"name\": \"test_db\", \"owner\": \"test_user\"}, {\"name\": \"app_db\", \"owner\": \"app_user\"}]"
            
            owners "[{\"name\": \"test_user\", \"password\": \"test_password\"}, {\"name\": \"app_user\", \"password\": \"app_password\"}]"
            
            users "[{\"name\": \"readonly_user\", \"permissions\": [\"test_db\"], \"password\": \"readonly_pass\"}]"
        }
    }
}
```

## Пример в JSON (простой)

```json
{
  "deploymentNodes": [{
    "name": "my-postgres",
    "environment": "Production",
    "technology": "postgresql",
    "properties": {
      "network_id": "enp56ve1bubg4m40h0r7",
      "subnet_id": "e9b78r22kijicpqo8fqp",
      "postgresql_version": "15",
      "resource_preset_id": "s2.micro",
      "disk_size": "100",
      "database_name": "test_db",
      "database_user": "test_user",
      "database_password": "test_password"
    }
  }]
}
```

## Пример в JSON (расширенный)

```json
{
  "deploymentNodes": [{
    "name": "my-postgres",
    "environment": "Production",
    "technology": "yandex_mdb_postgresql_cluster",
    "properties": {
      "cluster_name": "my-postgres-cluster",
      "cluster_description": "Production PostgreSQL cluster",
      "network_id": "enp56ve1bubg4m40h0r7",
      "zone": "ru-central1-a",
      "postgresql_version": "15",
      "resource_preset_id": "s2.small",
      "disk_type_id": "network-ssd",
      "disk_size": "100",
      "deletion_protection": "true",
      "hosts": "[{\"name\": \"postgres-host-1\", \"zone\": \"ru-central1-a\", \"subnet_id\": \"e9b78r22kijicpqo8fqp\"}]",
      "databases": "[{\"name\": \"test_db\", \"owner\": \"test_user\"}, {\"name\": \"app_db\", \"owner\": \"app_user\"}]",
      "owners": "[{\"name\": \"test_user\", \"password\": \"test_password\"}, {\"name\": \"app_user\", \"password\": \"app_password\"}]",
      "users": "[{\"name\": \"readonly_user\", \"permissions\": [\"test_db\"], \"password\": \"readonly_pass\"}]"
    }
  }]
}
```

