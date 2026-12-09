"""
Experimental card field encryption (not a PCI-DSS compliance claim).
Fernet (AES-128-CBC + HMAC) ile kart numarası ve CVV şifreleme.
"""
import os
from cryptography.fernet import Fernet

# Use a persistent key supplied by the environment.
_key = os.getenv("CARD_ENCRYPTION_KEY")
if not _key:
    raise RuntimeError("Set CARD_ENCRYPTION_KEY to a valid Fernet key.")

fernet = Fernet(_key.encode() if isinstance(_key, str) else _key)


def encrypt_card_field(value: str) -> str:
    """Kart alanını şifrele (card_number, cvv)"""
    return fernet.encrypt(value.encode()).decode()


def decrypt_card_field(encrypted_value: str) -> str:
    """Şifreli kart alanını çöz"""
    return fernet.decrypt(encrypted_value.encode()).decode()


def mask_card_number(card_number: str) -> str:
    """Kart numarasını maskele: **** **** **** 1234"""
    if len(card_number) >= 4:
        return "*" * (len(card_number) - 4) + card_number[-4:]
    return card_number
