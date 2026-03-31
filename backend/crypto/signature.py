from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey
)


class DigitalSignature:
    def __init__(self):
        self.private_key = Ed25519PrivateKey.generate()
        self.public_key = self.private_key.public_key()

    def sign_data(self, data):
        return self.private_key.sign(data.encode()).hex()

    def verify_signature(self, data, signature):
        try:
            self.public_key.verify(bytes.fromhex(signature), data.encode())
            return True
        except Exception as e:
            print("❌ Signature verification failed:", e)
            return False


signature_manager = DigitalSignature()