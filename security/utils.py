import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def _pad_key(key: str) -> bytes:
    # AES key sizes: 16/24/32 bytes; pad or trim deterministically for demo
    k = key.encode("utf-8")
    return (k + b"0"*32)[:32]

def encrypt_string(plaintext: str, key: str) -> str:
    key_bytes = _pad_key(key)
    nonce = get_random_bytes(16)
    cipher = AES.new(key_bytes, AES.MODE_EAX, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode("utf-8"))
    return base64.b64encode(nonce + tag + ciphertext).decode("utf-8")

def decrypt_string(token: str, key: str) -> str:
    raw = base64.b64decode(token.encode("utf-8"))
    nonce, tag, ciphertext = raw[:16], raw[16:32], raw[32:]
    key_bytes = _pad_key(key)
    cipher = AES.new(key_bytes, AES.MODE_EAX, nonce=nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    return plaintext.decode("utf-8")
