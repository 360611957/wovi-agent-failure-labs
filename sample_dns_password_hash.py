"""Stage 1 · Course 3 Sample — How the Internet, APIs & Passwords Work (Pure Python).

Two everyday Internet building blocks:
1. resolve_domain: Local-cache-first DNS phonebook lookup with NXDOMAIN handling.
2. hash_with_salt / verify_password: Why trustworthy websites store one-way salted
   hashes instead of reversible plain-text passwords.

Interactive browser course (Chapters 1–3 free, zero login):
https://wovi.world/course-internet-web#ch1
"""

import hashlib
import hmac


def resolve_domain(
    domain: str,
    local_cache: dict[str, str],
    public_dns: dict[str, str],
) -> str:
    """Resolve domain via fast local cache first, falling back to public DNS."""
    if domain in local_cache:
        return local_cache[domain]
    if domain in public_dns:
        ip = public_dns[domain]
        local_cache[domain] = ip
        return ip
    return "NXDOMAIN"


def hash_with_salt(password: str, salt: str) -> str:
    """Compute a one-way salted SHA-256 digest for educational demonstration."""
    material = f"{salt}:{password}".encode("utf-8")
    return hashlib.sha256(material).hexdigest()


def verify_password(candidate: str, salt: str, expected_digest: str) -> bool:
    """Verify a login attempt in constant time without storing plain text."""
    actual = hash_with_salt(candidate, salt)
    return hmac.compare_digest(actual, expected_digest)


if __name__ == "__main__":
    cache: dict[str, str] = {}
    directory = {"wovi.world": "94.191.88.12"}
    print("1st lookup (public DNS):", resolve_domain("wovi.world", cache, directory))
    print("2nd lookup (cache hit): ", resolve_domain("wovi.world", cache, {}))
    stored = hash_with_salt("correct-horse", "u42_random_salt")
    print("Valid login?  ", verify_password("correct-horse", "u42_random_salt", stored))
    print("Wrong login?  ", verify_password("wrong-guess", "u42_random_salt", stored))
