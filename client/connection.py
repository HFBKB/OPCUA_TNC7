from opcua import Client
import logging

def get_client(config):
    #parsing des variables de configuration
    url = config["opcua"]["url"]
    app_uri = config["opcua"]["application_uri"]
    app_cert_path = config["security"]["cert_path"]
    app_privKey_path = config["security"]["key_path"]
    NCserver_cert_path = config["security"]["server_cert"]
    username = config["auth"]["username"]
    password = config["auth"]["password"]

    client = Client(url)
    
    client.session_timeout = 600000  #TNC7 limite les sessions à 10 minutes
    client.application_uri = app_uri
    client.set_security_string(
        f"Basic256Sha256,SignAndEncrypt,{app_cert_path},{app_privKey_path}"
    )
    client.server_certificate = NCserver_cert_path
    client.set_user(username)
    client.set_password(password)
    return client

def connect_client(client):
    client.connect()
    logging.info("Connecté")

def disconnect_client(client):
    client.disconnect()
    logging.info("Déconnecté")