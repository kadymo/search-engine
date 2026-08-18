# hash DJB2
def hash_string(key: str) -> int:
    hash_val = 5381
    for char in key:
        hash_val = ((hash_val << 5) + hash_val) + ord(char)  # hash * 33 + ord(char)
    return hash_val


def hash_integer(key: int) -> int:
    return key * 2654435761