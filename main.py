from config.loader import load_config, display_config

from client.connection import get_client, connect_client, disconnect_client
from client.read import read_node, read_multiple_nodes
from client.call import call_method


import logging
logging.basicConfig(level=logging.WARNING)

# Chargement du fichier de configuration (Config.yaml)
config = load_config()
display_config(config)

# Connexion a OPCUA NC SERVER
client = None
try:
    client = get_client(config)
    connect_client(client)

# Lecture de nodes    
    # interrogation via node ids
    value = read_node(client, "ns=1;i=100994")
    print(f"Version NC : {value}")
    
    ## Nodes Hardcoded :( --> Préférer config.yaml
    #nodes = {
    #    "Manufacturer": "ns=1;i=52004",
    #    "Model": "ns=1;i=52003",
    #    "MCU": "ns=1;i=100994",
    #    "NCKERN": "ns=1;i=100993",
    #    "SIK": "ns=1;i=52001",
    #    "PLC": "ns=1;i=100995",
    #    "ControlUpTime": "ns=1;i=56031",
    #    "MachineUpTime": "ns=1;i=56033",
    #    "ProgramExecutionTime": "ns=1;i=56032"
    #    }
    
    # Nodes depuis fichier Yaml :)
    nodes = config["nodes"]

    values = read_multiple_nodes(client, nodes)

    for name, value in values.items():
        print(f"{name} : {value}")

# Appel de méthode
    result = call_method(
        client,
        "ns=1;i=57000;",   # Filesystem
        "i=13387",        # CreateDirectory
        "TestDir"
    )

    print(result)

    #.....
finally:
    # déconnexion de OPCUA NC SERVER si la connexion à fonctionné
    if client:
        disconnect_client(client) 