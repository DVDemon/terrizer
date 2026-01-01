# Structurizr to Terraform Converter

Приложение для генерации Terraform конфигураций из описаний deployment nodes в формате Structurizr JSON.

## Описание

Этот инструмент читает файл `workspace.json` в формате Structurizr, извлекает deployment nodes и генерирует Terraform файлы (main.tf, variables.tf, outputs.tf, terraform.tfvars) для управления инфраструктурой в Yandex Cloud.

## Поддерживаемые ресурсы

- **[Виртуальные машины](docs/vm.md)** (`yandex_compute_instance`)
- **[PostgreSQL кластеры](docs/postgresql.md)** (`yandex_mdb_postgresql_cluster`)
- **[Redis кластеры](docs/redis.md)** (`yandex_mdb_redis_cluster`)
- **[MongoDB кластеры](docs/mongodb.md)** (`yandex_mdb_mongodb_cluster`)
- **[S3 бакеты](docs/s3.md)** (`yandex_storage_bucket`)
- **[Kafka кластеры](docs/kafka.md)** (`yandex_mdb_kafka_cluster`)

## Установка и настройка

Перед началом работы необходимо установить Terraform и настроить работу с Yandex Cloud. Подробные инструкции см. в разделе [Установка и настройка](docs/setup.md).

## Использование

### Переменные окружения

Установите следующие переменные окружения:

```bash
export yandex_token="your-oauth-token"
export cloud_id="your-cloud-id"
export folder_id="your-folder-id"
export zone="ru-central1-a"
export deploymentEnvironment="Production"
```

### Запуск

```bash
cd src
python main.py
```

Приложение:
- Читает `input/workspace.json`
- Фильтрует deployment nodes по `deploymentEnvironment`
- Генерирует Terraform файлы в директорию `output/`

## Структура проекта

```
/workspaces
├── src/                    # Исходный код приложения
│   ├── main.py            # Главный модуль
│   ├── parser.py          # Парсинг Structurizr JSON
│   ├── generator.py       # Генерация Terraform файлов
│   └── template_loader.py # Загрузка Jinja2 шаблонов
├── jinja/                 # Jinja2 шаблоны
│   ├── main.tf.j2
│   ├── variables.tf.j2
│   ├── outputs.tf.j2
│   └── terraform.tfvars.j2
├── input/                 # Входные файлы
│   └── workspace.json    # Structurizr workspace
├── output/                # Сгенерированные Terraform файлы
└── docs/                  # Документация
    ├── setup.md          # Установка и настройка
    ├── vm.md             # Виртуальные машины
    ├── postgresql.md     # PostgreSQL кластеры
    ├── redis.md          # Redis кластеры
    ├── mongodb.md        # MongoDB кластеры
    ├── s3.md             # S3 бакеты
    └── kafka.md          # Kafka кластеры
```

## Зависимости

Установите зависимости из `.devcontainer/requirements.txt`:

```bash
pip install -r .devcontainer/requirements.txt
```

## Примечания

1. **Технология** определяется по полю `technology` в deploymentNode
2. **Окружение** фильтруется по переменной окружения `deploymentEnvironment`
3. **Автоматическое создание** hosts/databases/owners происходит, если они не указаны явно
4. **JSON строки** для сложных свойств (hosts, databases, owners, users) должны быть валидным JSON
5. **Пароли** для PostgreSQL owners/users могут быть `null` - в этом случае они будут сгенерированы автоматически через `random_password`


