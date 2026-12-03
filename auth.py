import hashlib
import hmac
import secrets

def hash_pass(password):
    salt = secrets.token_bytes(10)
    digest = hashlib.pbkdf2_hmac("sha256",password.encode("utf-8"), salt, 200000)
    return salt.hex() + "$" + digest.hex()


def check_pass(typed_pass, stored_pass):
    salt_hex, digest_hex = stored_pass.split("$")
    salt = bytes.fromhex(salt_hex)
    digest = hashlib.pbkdf2_hmac("sha256", typed_pass.encode("utf-8"), salt, 200000)
    return hmac.compare_digest(digest.hex(), digest_hex)
