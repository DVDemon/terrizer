workspace {
    !identifiers hierarchical
    model {
        my_system = softwareSystem "system name"{
            srv1 = container "Service 1" 
        }
        deploymentEnvironment "Production" {
            deploymentNode "network_zone" {
                deploymentNode "my-pg1" {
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
        }         
    }
    views {
        deployment my_system "Production" {
            include *
            autoLayout 
        }
    }
}