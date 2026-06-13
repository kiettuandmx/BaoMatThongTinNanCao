import os
import rsa


class RSACipher:
    def __init__(self):
        self.keys_dir = os.path.join(os.path.dirname(__file__), "keys")
        self.public_key_path = os.path.join(self.keys_dir, "publicKey.pem")
        self.private_key_path = os.path.join(self.keys_dir, "privateKey.pem")

    def generate_keys(self):
        public_key, private_key = rsa.newkeys(512)
        with open(self.public_key_path, "wb") as public_file:
            public_file.write(public_key.save_pkcs1("PEM"))
        with open(self.private_key_path, "wb") as private_file:
            private_file.write(private_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(self.private_key_path, "rb") as private_file:
            private_key = rsa.PrivateKey.load_pkcs1(private_file.read())
        with open(self.public_key_path, "rb") as public_file:
            public_key = rsa.PublicKey.load_pkcs1(public_file.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode(), key)

    def decrypt(self, ciphertext, key):
        return rsa.decrypt(ciphertext, key).decode()

    def sign(self, message, private_key):
        return rsa.sign(message.encode(), private_key, "SHA-1")

    def verify(self, message, signature, public_key):
        try:
            rsa.verify(message.encode(), signature, public_key)
            return True
        except:
            return False
