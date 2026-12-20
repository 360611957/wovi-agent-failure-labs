import unittest
from sample_dns_password_hash import (
    hash_with_salt,
    resolve_domain,
    verify_password,
)


class TestSampleInternetSecurity(unittest.TestCase):
    def test_dns_caches_public_lookup_and_handles_nxdomain(self) -> None:
        cache: dict[str, str] = {}
        public_dns = {"wovi.world": "94.191.88.12"}
        self.assertEqual(resolve_domain("wovi.world", cache, public_dns), "94.191.88.12")
        self.assertEqual(cache["wovi.world"], "94.191.88.12")
        self.assertEqual(resolve_domain("wovi.world", cache, {}), "94.191.88.12")
        self.assertEqual(resolve_domain("missing.invalid", cache, public_dns), "NXDOMAIN")

    def test_salted_password_hash_separates_identical_passwords(self) -> None:
        h1 = hash_with_salt("hunter2", "salt_alice")
        h2 = hash_with_salt("hunter2", "salt_bob")
        self.assertNotEqual(h1, h2)
        self.assertTrue(verify_password("hunter2", "salt_alice", h1))
        self.assertFalse(verify_password("wrong", "salt_alice", h1))


if __name__ == "__main__":
    unittest.main()
