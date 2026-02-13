from django.conf import settings

AES_KEY = settings.AES_SECRET_KEY.encode("utf-8")  # 32 bytes for AES-256
AES_IV = settings.AES_IV.encode("utf-8")  # 16 bytes for CBC
