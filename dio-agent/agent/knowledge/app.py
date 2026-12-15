import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


_ALGORITMO_HASH = "pbkdf2_sha256"
_ITERACOES_HASH = 600_000
_TAMANHO_SALT = 16
_TAMANHO_HASH = 32
_TAMANHO_MAX_SENHA = 1024

# Mantém o custo de verificação semelhante para usuários inexistentes.
_HASH_DUMMY = (
    f"{_ALGORITMO_HASH}${_ITERACOES_HASH}$"
    f"{'00' * _TAMANHO_SALT}${'00' * _TAMANHO_HASH}"
)


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 individual para armazenar no lugar da senha."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    senha_bytes = senha.encode("utf-8")
    if len(senha_bytes) > _TAMANHO_MAX_SENHA:
        raise ValueError("A senha excede o tamanho máximo permitido.")

    salt = secrets.token_bytes(_TAMANHO_SALT)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha_bytes, salt, _ITERACOES_HASH
    )
    return f"{_ALGORITMO_HASH}${_ITERACOES_HASH}${salt.hex()}${digest.hex()}"


def _verificar_hash_senha(senha, hash_armazenado):
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes_texto, salt_texto, digest_esperado_texto = (
            hash_armazenado.split("$")
        )
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_texto)
        digest_esperado = bytes.fromhex(digest_esperado_texto)
    except (ValueError, TypeError):
        return False

    # Limites impedem hashes corrompidos no banco de causar custo arbitrário.
    if (
        algoritmo != _ALGORITMO_HASH
        or not 100_000 <= iteracoes <= 1_000_000
        or len(salt) != _TAMANHO_SALT
        or len(digest_esperado) != _TAMANHO_HASH
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes
    )
    return hmac.compare_digest(digest_calculado, digest_esperado)


def fazer_login(usuario, senha, db_path="banco_de_dados.db"):
    """Valida credenciais contra hashes; db_path deve ser configuração confiável.

    A tabela usuarios precisa ter username e password_hash. Não passe o caminho
    do banco recebido de uma requisição ou de outra entrada não confiável.
    """
    if (
        not isinstance(usuario, str)
        or not usuario
        or len(usuario) > 256
        or not isinstance(senha, str)
        or not senha
        or len(senha.encode("utf-8")) > _TAMANHO_MAX_SENHA
    ):
        _verificar_hash_senha(senha, _HASH_DUMMY)
        return "Acesso Negado."

    with closing(sqlite3.connect(db_path)) as conexao:
        cursor = conexao.execute(
            "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()

    hash_armazenado = resultado[0] if resultado else _HASH_DUMMY
    if resultado is not None and _verificar_hash_senha(senha, hash_armazenado):
        return "Acesso Permitido!"
    return "Acesso Negado."
