import unittest
from sample_dsa_cache import decode_cache_address


class TestSampleDsaCache(unittest.TestCase):
    def test_slices_tag_set_index_and_64b_offset(self):
        self.assertEqual(
            decode_cache_address(0x05A3, offset_bits=6, index_bits=4),
            {"tag": 1, "set_index": 6, "block_offset": 35},
        )
        # Addresses 1024 bytes apart map to the exact same cache set (thrashing stride)
        a = decode_cache_address(0x05A3)
        b = decode_cache_address(0x05A3 + 1024)
        self.assertEqual(a["set_index"], b["set_index"])
        self.assertNotEqual(a["tag"], b["tag"])


if __name__ == "__main__":
    unittest.main()
