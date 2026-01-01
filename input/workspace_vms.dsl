workspace {
    !identifiers hierarchical
    model {
        my_system = softwareSystem "system name"{
            srv1 = container "Service 1" 
        }
        deploymentEnvironment "Production" {
            deploymentNode "network_zone" {
                deploymentNode "my-server1" {
                    technology "yandex_compute_instance"
                    containerInstance my_system.srv1
                    properties {                        
                        vm_name         my-vm1
                        platform_id     standard-v1
                        cores           2
                        memory          4
                        image_id        fd80mrhj8fl2oe87o4e1
                        disk_size       20
                        disk_type       network-ssd
                        subnet_id       e9b78r22kijicpqo8fqp
                        enable_nat      true
                        ssh_user        ubuntu
                        ssh_public_key  "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCjGVVk/Sd9/zNVTVdKs29/SrgxCT3vGaGc9udfo9HmpFcqCVMV1VPUJEDkgyLMG2FHAZxwyKUwxnCFkHlpjGoTL8iTyKYXctJg+PTcyDz/ewe9mRmSCotknkhpXNEptnBp4dpWlHMleqSb3p0l4fvN5Ay5KSh3GrVUxM5MUaelGI1+MNztMS8RCaP9dDhh6QJ1G/mQJ/M/bviaFWKjsViB4zhCDWSZSEzcj059czs4ZJamgPVtR96x1iGb7vAsFO+zFXZq6rARBpE3YcWNQhUGdW6a1CeZ4nM6FRlwTvb/7XrWqvCWXjXcmIVN9EAYL9KrBYaADWUipktQzgICi8m8567wLDRZrbdYSh4rAWKako33sFBXXCvsXZ1VxYfKBUW2wNGFsmFV1KA8zudsdMn0XSeEQcsxKNeDIgcMPbfWX8yfPGca1+qsGYaZNp+rCVNYbHNtTS92Cf20/4i8b8Q6ILa9JgE0AcIB9rwCVFyBCv2DRBjyDR6HSZvmR49FiufnkCEt7xOAJqNBzE2iJM0UFBqtqs+GtaTf2ey3/MMo4NrhF8lZnVocwMDbKA53X6TTIi/g0AVV5C87bUJqOwuCHo3ihutlr9BVxx+DAmxvguZ30zJX7/p3JOrR0+/32cQ7U8tzAoT5dPgdUhHdYkykVWB6vEDnbOVyRd3GXd6I7w== ddzuba@yandex.ru"
                    }
                }

                deploymentNode "my-server2" {
                    technology "yandex_compute_instance"
                    containerInstance my_system.srv1
                    properties {                        
                        vm_name         my-vm2
                        platform_id     standard-v1
                        cores           2
                        memory          4
                        image_id        fd80mrhj8fl2oe87o4e1
                        disk_size       20
                        disk_type       network-ssd
                        subnet_id       e9b78r22kijicpqo8fqp
                        enable_nat      true
                        ssh_user        ubuntu
                        ssh_public_key  "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCjGVVk/Sd9/zNVTVdKs29/SrgxCT3vGaGc9udfo9HmpFcqCVMV1VPUJEDkgyLMG2FHAZxwyKUwxnCFkHlpjGoTL8iTyKYXctJg+PTcyDz/ewe9mRmSCotknkhpXNEptnBp4dpWlHMleqSb3p0l4fvN5Ay5KSh3GrVUxM5MUaelGI1+MNztMS8RCaP9dDhh6QJ1G/mQJ/M/bviaFWKjsViB4zhCDWSZSEzcj059czs4ZJamgPVtR96x1iGb7vAsFO+zFXZq6rARBpE3YcWNQhUGdW6a1CeZ4nM6FRlwTvb/7XrWqvCWXjXcmIVN9EAYL9KrBYaADWUipktQzgICi8m8567wLDRZrbdYSh4rAWKako33sFBXXCvsXZ1VxYfKBUW2wNGFsmFV1KA8zudsdMn0XSeEQcsxKNeDIgcMPbfWX8yfPGca1+qsGYaZNp+rCVNYbHNtTS92Cf20/4i8b8Q6ILa9JgE0AcIB9rwCVFyBCv2DRBjyDR6HSZvmR49FiufnkCEt7xOAJqNBzE2iJM0UFBqtqs+GtaTf2ey3/MMo4NrhF8lZnVocwMDbKA53X6TTIi/g0AVV5C87bUJqOwuCHo3ihutlr9BVxx+DAmxvguZ30zJX7/p3JOrR0+/32cQ7U8tzAoT5dPgdUhHdYkykVWB6vEDnbOVyRd3GXd6I7w== ddzuba@yandex.ru"
                    }
                }
            }
        }         
    }
    views {
        deployment my_system "Production" {
            include *
            autoLayout 
        }
    }
}