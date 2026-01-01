workspace {
    !identifiers hierarchical
    model {
        my_system = softwareSystem "system name"{
            srv1 = container "Service 1" 
        }
        deploymentEnvironment "Production" {
            deploymentNode "network_zone" {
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
                        user_roles          "[\"readWrite\", \"mdbDbAdmin\"]"
                        resource_preset_id  s2.micro
                        disk_type_id        network-ssd
                        disk_size           100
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