workspace {
    !identifiers hierarchical
    model {
        my_system = softwareSystem "system name"{
            srv1 = container "Service 1" 
        }
        deploymentEnvironment "Production" {
            deploymentNode "network_zone" {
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
        }         
    }
    views {
        deployment my_system "Production" {
            include *
            autoLayout 
        }
    }
}