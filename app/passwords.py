import hashlib
import secrets
import hmac

def hash_password(password):
    salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()
    return salt + ":" +hashed

def verify_password(password, stored_password):
    salt, hashed = stored_password.split(":")

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()

    return hmac.compare_digest(new_hash,hashed)