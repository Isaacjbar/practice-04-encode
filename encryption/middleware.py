import json

from django.http import JsonResponse

from .utils import aes_encrypt, aes_decrypt


class AESMiddleware:
    """
    Transparent AES-256-CBC encryption middleware.

    - Decrypts incoming request body when header X-Encrypted: true is present
    - Encrypts outgoing JSON responses back to the client
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        is_encrypted = request.headers.get("X-Encrypted") == "true"

        # --- Decrypt incoming request ---
        if is_encrypted and request.body:
            try:
                envelope = json.loads(request.body)
                decrypted_json = aes_decrypt(envelope["data"])
                request._body = decrypted_json.encode("utf-8")
                request.decrypted_data = json.loads(decrypted_json)
            except Exception:
                return JsonResponse({"error": "Decryption failed"}, status=400)

        response = self.get_response(request)

        # --- Encrypt outgoing response ---
        if is_encrypted and hasattr(response, "content"):
            content_type = response.get("Content-Type", "")
            if "application/json" in content_type:
                original = response.content.decode("utf-8")
                encrypted = aes_encrypt(original)
                response.content = json.dumps({"data": encrypted}).encode("utf-8")

        return response
