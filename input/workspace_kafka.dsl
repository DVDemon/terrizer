workspace {
    !identifiers hierarchical
    model {
        my_system = softwareSystem "system name"{
            srv1 = container "Service 1" 
        }
        deploymentEnvironment "Production" {
            deploymentNode "my-kafka" {
                technology "kafka"
                containerInstance my_system.srv1
                properties {
                    kafka_version             3.6
                    brokers_count             1
                    network_id                enp56ve1bubg4m40h0r7
                    assign_public_ip          true
                    rest_api_enabled          true
                    kafka_ui_enabled          true
                    kafka_resource_preset_id  s2.micro
                    kafka_disk_type_id        network-ssd
                    kafka_disk_size           100
                    zookeeper_disk_size       10
                    log_retention_ms          604800000
                    num_partitions            3
                    users                     "[{\"name\": \"producer-application\", \"password\": \"password\", \"permissions\": [{\"topic_name\": \"input\", \"role\": \"ACCESS_ROLE_PRODUCER\"}]}]"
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