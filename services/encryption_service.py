from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

class EncryptionService:
    def __init__(self):
        self.aes_key = b'1234567890123456'

    def encrypt(self, data: str):
        data_bytes = data.encode('utf-8')
        cipher = AES.new(self.aes_key, AES.MODE_OCB)
        ciphertext, tag = cipher.encrypt_and_digest(data_bytes)
        return cipher.nonce, ciphertext, tag

    def decrypt(self, nonce: bytes, ciphertext: bytes, tag: bytes):
        cipher = AES.new(self.aes_key, AES.MODE_OCB, nonce=nonce)
        message = cipher.decrypt_and_verify(ciphertext, tag)
        return message.decode('utf-8')