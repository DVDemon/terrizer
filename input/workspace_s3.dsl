workspace {
    !identifiers hierarchical
    model {
        my_system = softwareSystem "system name"{
            srv1 = container "Service 1" 
        }
        deploymentEnvironment "Production" {
            deploymentNode "network_zone" {
                deploymentNode "my-mongodb" {
                    technology "s3"
                    containerInstance my_system.srv1
                    properties {
                        bucket_name              my-bucket-99999
                        allow_public_read        true
                        allow_public_list        false
                        versioning_enabled       false
                        sse_algorithm            AES256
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