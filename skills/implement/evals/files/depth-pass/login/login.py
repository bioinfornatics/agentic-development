"""Help desk login (hypothetical fixture)."""
import hashlib
import hmac

CURRENT_ITERATIONS = 600_000
# Iteration counts used since launch, oldest first; kept so old hashes still verify.
POLICY_HISTORY = (27_500, 100_000, 310_000, CURRENT_ITERATIONS)


def derive(password, salt, iterations):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)


def _make_user(email, password, iterations=CURRENT_ITERATIONS):
    salt = hashlib.sha256(email.encode()).digest()[:16]
    return {"email": email, "salt": salt, "iterations": iterations,
            "hash": derive(password, salt, iterations)}


USERS_BY_EMAIL = {u["email"]: u for u in (
    _make_user("ana@example.test", "correct horse"),
    _make_user("bo@example.test", "battery staple"),
)}


def _needs_rehash(user, password):
    return derive(password, user["salt"], CURRENT_ITERATIONS) != user["hash"]


def authenticate(email, password):
    user = USERS_BY_EMAIL.get(email)
    if user is None:
        return False
    for iterations in POLICY_HISTORY:
        if hmac.compare_digest(derive(password, user["salt"], iterations), user["hash"]):
            if _needs_rehash(user, password):
                user.update(_make_user(email, password))
            return True
    return False
