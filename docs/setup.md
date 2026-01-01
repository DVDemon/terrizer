# Установка и настройка

Это руководство поможет вам установить Terraform и настроить работу с Yandex Cloud через консоль `yc`.

## Установка Terraform

### Linux

#### Способ 1: Через пакетный менеджер

**Ubuntu/Debian:**
```bash
# Добавить репозиторий HashiCorp
curl -fsSL https://apt.releases.hashicorp.com/gpg | sudo apt-key add -
sudo apt-add-repository "deb [arch=$(dpkg --print-architecture)] https://apt.releases.hashicorp.com $(lsb_release -cs) main"
sudo apt update
sudo apt install terraform
```

**CentOS/RHEL:**
```bash
# Добавить репозиторий HashiCorp
sudo yum install -y yum-utils
sudo yum-config-manager --add-repo https://rpm.releases.hashicorp.com/RHEL/hashicorp.repo
sudo yum install terraform
```

#### Способ 2: Ручная установка

```bash
# Скачать последнюю версию
TERRAFORM_VERSION="1.6.0"
wget https://releases.hashicorp.com/terraform/${TERRAFORM_VERSION}/terraform_${TERRAFORM_VERSION}_linux_amd64.zip

# Распаковать
unzip terraform_${TERRAFORM_VERSION}_linux_amd64.zip

# Переместить в PATH
sudo mv terraform /usr/local/bin/

# Проверить установку
terraform version
```

### macOS

```bash
# Используя Homebrew
brew install terraform

# Или используя MacPorts
sudo port install terraform
```

### Windows

1. Скачайте бинарный файл с [официального сайта](https://www.terraform.io/downloads)
2. Распакуйте архив
3. Добавьте путь к `terraform.exe` в переменную окружения `PATH`

## Установка Yandex Cloud CLI (yc)

### Linux

```bash
# Скачать и установить
curl -sSL https://storage.yandexcloud.net/yandexcloud-yc/install.sh | bash

# Перезагрузить shell или выполнить
exec -l $SHELL

# Проверить установку
yc version
```

### macOS

```bash
# Используя Homebrew
brew install yandex-cloud-cli

# Или скачать вручную
curl -sSL https://storage.yandexcloud.net/yandexcloud-yc/install.sh | bash
exec -l $SHELL
```

### Windows

1. Скачайте установщик с [официального сайта](https://cloud.yandex.ru/docs/cli/quickstart)
2. Запустите установщик
3. Следуйте инструкциям установщика

## Настройка Yandex Cloud CLI

### Инициализация

```bash
# Запустить инициализацию
yc init
```

В процессе инициализации вам будет предложено:
1. Выбрать облако (или создать новое)
2. Выбрать каталог (или создать новый)
3. Выбрать зону доступности по умолчанию
4. Создать профиль (или использовать default)

### Получение OAuth токена

Для работы с Yandex Cloud через Terraform необходим OAuth токен. Получить его можно несколькими способами:

#### Способ 1: Через веб-интерфейс

1. Перейдите на [страницу получения токена](https://oauth.yandex.ru/authorize?response_type=token&client_id=1a6990aa636648f9b2ef855e7ce35e76)
2. Авторизуйтесь в Yandex
3. Скопируйте полученный токен

#### Способ 2: Через yc CLI

```bash
# Получить OAuth токен через браузер
yc config set token $(yc iam create-token)
```

### Получение идентификаторов

После инициализации `yc` вы можете получить необходимые идентификаторы:

```bash
# Получить ID облака
yc config get cloud-id

# Получить ID каталога
yc config get folder-id

# Получить список зон доступности
yc compute zone list
```

### Настройка переменных окружения

Установите переменные окружения для работы с Terraform:

```bash
# OAuth токен
export yandex_token="your-oauth-token"

# ID облака
export cloud_id="your-cloud-id"

# ID каталога
export folder_id="your-folder-id"

# Зона доступности
export zone="ru-central1-a"

# Окружение для фильтрации deployment nodes
export deploymentEnvironment="Production"
```

Для постоянного использования добавьте эти переменные в `~/.bashrc` или `~/.zshrc`:

```bash
echo 'export yandex_token="your-oauth-token"' >> ~/.bashrc
echo 'export cloud_id="your-cloud-id"' >> ~/.bashrc
echo 'export folder_id="your-folder-id"' >> ~/.bashrc
echo 'export zone="ru-central1-a"' >> ~/.bashrc
echo 'export deploymentEnvironment="Production"' >> ~/.bashrc
source ~/.bashrc
```

## Настройка Terraform провайдера для Yandex Cloud

Создайте файл `provider.tf` в директории с Terraform конфигурацией:

```hcl
terraform {
  required_providers {
    yandex = {
      source  = "yandex-cloud/yandex"
      version = "~> 0.100.0"
    }
  }
}

provider "yandex" {
  token     = var.yandex_token
  cloud_id  = var.cloud_id
  folder_id = var.folder_id
  zone      = var.zone
}
```

## Проверка настройки

### Проверка yc CLI

```bash
# Проверить текущую конфигурацию
yc config list

# Проверить доступ к облаку
yc compute instance list
```

### Проверка Terraform

```bash
# Проверить версию
terraform version

# Инициализировать провайдер (в директории с Terraform файлами)
terraform init

# Проверить конфигурацию
terraform validate
```

## Создание сервисного аккаунта (опционально)

Для production окружений рекомендуется использовать сервисный аккаунт вместо OAuth токена:

```bash
# Создать сервисный аккаунт
yc iam service-account create --name terraform-sa

# Назначить роли
yc resource-manager folder add-access-binding <folder-id> \
  --role editor \
  --subject serviceAccount:<service-account-id>

# Создать ключ для сервисного аккаунта
yc iam key create --service-account-id <service-account-id> --output key.json
```

Затем используйте ключ в Terraform:

```hcl
provider "yandex" {
  service_account_key_file = "key.json"
  cloud_id                 = var.cloud_id
  folder_id                = var.folder_id
  zone                     = var.zone
}
```

## Дополнительные ресурсы

- [Документация Terraform](https://www.terraform.io/docs)
- [Документация Yandex Cloud CLI](https://cloud.yandex.ru/docs/cli/)
- [Документация Terraform провайдера Yandex Cloud](https://registry.terraform.io/providers/yandex-cloud/yandex/latest/docs)

