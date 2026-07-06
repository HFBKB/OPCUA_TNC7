from opcua import Client
import logging

def read_node(client: Client, node_id):
    node = client.get_node(node_id)
    value = node.get_value()
    return value

def read_multiple_nodes(client: Client, nodes: dict):
    results = {}

    for name, node_id in nodes.items():
        try:
            value = read_node(client, node_id)
        except Exception as e:
            logging.error(f"Erreur lecture {name} : {e}")
            value = "Error"

        results[name] = value
        #print(f"Lecture de {name} ({node_id})")
    
    return results
