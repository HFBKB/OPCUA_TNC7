# clé privée en PKCS#8 DIRECT ✅
openssl genpkey -algorithm RSA -out ./Certificats/client/client_privKey.pem -pkeyopt rsa_keygen_bits:2048

# certificat avec config OPC UA
openssl req -x509 -nodes -days 3650 `
  -key ./Certificats/client/client_privKey.pem `
  -out ./Certificats/client/clientOwnX509cert.pem `
  -config opcua_client_cert.cnf

# conversion DER
openssl x509 -in ./Certificats/client/clientOwnX509cert.pem -outform der -out ./Certificats/client/clientOwnX509cert.der

Remove-Item "./Certificats/client/clientOwnX509cert.pem"
