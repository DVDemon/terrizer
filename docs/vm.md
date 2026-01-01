# Виртуальные машины (VM)

Документация по настройке виртуальных машин через deployment nodes в Structurizr.

## Технология

- `technology`: `"vm"` или `"yandex_compute_instance"`

## Обязательные properties

```json
{
  "name": "my-server",
  "environment": "Production",
  "technology": "vm",
  "properties": {
    "vm_name": "my-vm",
    "subnet_id": "e9b78r22kijicpqo8fqp",
    "ssh_public_key": "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQC..."
  }
}
```

## Полный список properties для VM

| Property | Тип | Обязательное | По умолчанию | Описание |
|----------|-----|--------------|--------------|----------|
| `vm_name` | string | Нет | `name` из deploymentNode | Имя виртуальной машины |
| `platform_id` | string | Нет | `standard-v1` | Платформа (standard-v1, standard-v2) |
| `cores` | number | Нет | `2` | Количество CPU ядер |
| `memory` | number | Нет | `4` | Объем памяти в GB |
| `image_id` | string | Нет | `fd80mrhj8fl2oe87o4e1` | ID образа (Ubuntu 22.04) |
| `disk_size` | number | Нет | `20` | Размер диска в GB |
| `disk_type` | string | Нет | `network-ssd` | Тип диска (network-ssd, network-hdd) |
| `subnet_id` | string | **Да** | - | ID подсети |
| `enable_nat` | boolean | Нет | `true` | Включить NAT для доступа в интернет |
| `ssh_user` | string | Нет | `ubuntu` | Пользователь для SSH |
| `ssh_public_key` | string | **Да** | - | SSH публичный ключ |

## Пример в Structurizr DSL

```dsl
deploymentEnvironment "Production" {
    deploymentNode "my-server" {
        technology "vm"
        containerInstance my_system.srv1
        properties {
            vm_name          my-vm
            platform_id      standard-v1
            cores            2
            memory           4
            image_id         fd80mrhj8fl2oe87o4e1
            disk_size        20
            disk_type        network-ssd
            subnet_id        e9b78r22kijicpqo8fqp
            enable_nat       true
            ssh_user         ubuntu
            ssh_public_key   "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQC..."
        }
    }
}
```

## Пример в JSON

```json
{
  "deploymentNodes": [{
    "name": "my-server",
    "environment": "Production",
    "technology": "vm",
    "properties": {
      "vm_name": "my-vm",
      "platform_id": "standard-v1",
      "cores": "2",
      "memory": "4",
      "image_id": "fd80mrhj8fl2oe87o4e1",
      "disk_size": "20",
      "disk_type": "network-ssd",
      "subnet_id": "e9b78r22kijicpqo8fqp",
      "enable_nat": "true",
      "ssh_user": "ubuntu",
      "ssh_public_key": "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQC..."
    }
  }]
}
```

