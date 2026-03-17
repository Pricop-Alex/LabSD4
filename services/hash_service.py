from passlib.hash import pbkdf2_sha256

class HashService:
    def hash_password(self, password: str) -> str:
        return pbkdf2_sha256.hash(password)

    def verify_password(self, password: str, password_hash: str) -> bool:
        return pbkdf2_sha256.verify(password, password_hash)