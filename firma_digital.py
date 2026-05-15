from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

# Cargar clave pública
with open("clave_publica_bob.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())
# Cargar mensaje y firma
with open("mensaje.txt", "rb") as f:
    mensaje = f.read()
with open("firma_bob.bin", "rb") as f:
    firma = f.read()
# Verificar firma
try:
    public_key.verify(
        firma,
        mensaje,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256(),
    )
    print("Firma válida: el mensaje es auténtico.")
except Exception:
    print("Firma inválida o el mensaje fue alterado.")
