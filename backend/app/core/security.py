import secrets
import hashlib

# token direcionado ao aplicativo
def gerar_token():
  return secrets.token_urlsafe(32)


# token utilizado para salvar no banco de dados
def hash_token(token: str):
  return hashlib.sha256(token.encode).hexdigest()