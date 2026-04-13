import bcrypt


class HashUtil:
    @staticmethod
    def hash(value: str) -> str:
        value_bytes = value.encode("utf-8")
        salt = bcrypt.gensalt()
        hashed_value = bcrypt.hashpw(value_bytes, salt)
        return hashed_value.decode("utf-8")

    @staticmethod
    def verify(value: str, hashed_value: str) -> bool:
        value_bytes = value.encode("utf-8")
        hashed_value_bytes = hashed_value.encode("utf-8")
        return bcrypt.checkpw(value_bytes, hashed_value_bytes)
