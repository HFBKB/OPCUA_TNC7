import yaml

def load_config(path="config/config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)


def display_config(config):
    opcua = config["opcua"]
    security = config["security"]
    auth = config["auth"]

    url = opcua["url"]
    uri = opcua["application_uri"]

    client_cert_path = security["cert_path"]
    client_privKey_path = security["key_path"]
    server_cert_path = security["server_cert"]

    username = auth["username"]
    #password = auth["password"]

    print("\n--- OPCUA ---")
    print(f"URL             : {url}")
    print(f"Application URI : {uri}")

    print("\n--- SECURITY ---")
    print(f"Client cert     : {client_cert_path}")
    print(f"Private key     : {client_privKey_path}")
    print(f"Server cert     : {server_cert_path}")

    print("\n--- AUTH ---")
    print(f"Username        : {username}")
    print(f"Password        : ******")
    print("-------------------------\n")

if __name__ == "__main__":
    config = load_config()
    display_config(config)






