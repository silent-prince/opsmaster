
NODES = {
        "localhost": {
        "host": "localhost",
        "username": "vikas",
        "name": "Liferay Node 1",
        "services":["liferay","linux"]
    },

    "MI LOBO QA 1": {
        "host": "mi-lobo-us-east-2a-qa2-liferay-01-vpc.mi-lobo.com",
        "port": 63022,
        "username": "vikask",
        "name": "mi-lobo-qa2-liferay-1",

        "bastion_host": "mi-lobo-qa2-bastion.mi-lobo.com",
        "bastion_port": 63022,
        "services":["liferay","linux"]
    },

    "MI LOBO QA 2": {
        "host": "mi-lobo-us-east-2b-qa2-liferay-01-vpc.mi-lobo.com",
        "port": 63022,
        "username": "vikask",
        "name": "mi-lobo-qa2-liferay-2",

        "bastion_host": "mi-lobo-qa2-bastion.mi-lobo.com",
        "bastion_port": 63022,
        "services":["liferay","linux"]
    },

    "C2 Server": {
        "host": "c2.rivetlogic.com",
        "port": 63022,
        "username": "vikask",
        "name": "C2 Server",
        "bastion_host": None,
        "bastion_port": None ,
        "services":["c2_server"],
        "managed_nodes":{
            "QA2":{
                "mi-lobo-qa2-alfresco-public-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
                "mi-lobo-qa2-alfresco-internal-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
                "mi-lobo-qa2-solr-index-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
                "mi-lobo-qa2-alf-solr-internal-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
                "mi-lobo-qa2-liferay-public-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
                "mi-lobo-qa2-liferay-internal-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
                "mi-lobo-qa2-lfsolr-internal-lb":{"profile":"mi-lobo-east2","region":"us-east-2"},
            },
            "PROD2":{
                "mi-lobo-prod2-alf-internal-lb":{"profile":"mi-lobo-east"},
                "mi-lobo-prod2-alf-public-lb":{"profile":"mi-lobo-east"},
                "mi-lobo-prod2-solr-index":{"profile":"mi-lobo-east","region":"us-east-1"},
                "mi-lobo-prod2-alfsolr-internal":{"profile":"mi-lobo-east","region":"us-east-1"}
            },
            "PROD":{
                "mi-lobo-prod-liferay-dxp":{"profile":"mi-lobo-east"},
                "mi-lobo-prod-liferay-dxp-public":{"profile":"mi-lobo-east"},
                "mi-lobo-prod-liferay-dxp-solr":{"profile":"mi-lobo-east","region":"us-east-1"},
            },
           
        },
    },
}

