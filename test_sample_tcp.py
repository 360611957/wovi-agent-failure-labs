import unittest
from sample_tcp_window import usable_send_window


class TestSampleTcpWindow(unittest.TestCase):
    def test_respects_flow_and_congestion_ceilings_with_zero_clamp(self):
        self.assertEqual(usable_send_window(48, 24, 14), 10)
        self.assertEqual(usable_send_window(8, 24, 14), 0)
        self.assertEqual(usable_send_window(48, 0, 0), 0)


if __name__ == "__main__":
    unittest.main()
