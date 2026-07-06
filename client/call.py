from opcua import Client
import logging

def call_method(client: Client, object_id, method_id,*args):
    object_node = client.get_node(object_id)
    method_node = client.get_node(method_id)

    result = object_node.call_method(method_node,*args)

    return result

