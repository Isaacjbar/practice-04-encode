import base64

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

from .constants import AES_KEY, AES_IV


def aes_encrypt(plaintext: str) -> str:
    """Encrypt plaintext with AES-256-CBC and return base64-encoded ciphertext."""
    cipher = AES.new(AES_KEY, AES.MODE_CBC, iv=AES_IV)
    padded = pad(plaintext.encode("utf-8"), AES.block_size)
    ciphertext = cipher.encrypt(padded)
    return base64.b64encode(ciphertext).decode("utf-8")


def aes_decrypt(ciphertext_b64: str) -> str:
    """Decrypt base64-encoded AES-256-CBC ciphertext and return plaintext."""
    cipher = AES.new(AES_KEY, AES.MODE_CBC, iv=AES_IV)
    ciphertext = base64.b64decode(ciphertext_b64)
    decrypted = cipher.decrypt(ciphertext)
    plaintext = unpad(decrypted, AES.block_size)
    return plaintext.decode("utf-8")
