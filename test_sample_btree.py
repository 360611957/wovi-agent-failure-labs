import unittest
from sample_btree_routing import route_btree_page


class TestSampleBTreeRouting(unittest.TestCase):
    def test_routes_left_boundary_and_right_branches(self):
        seps = [20, 50, 80]
        kids = [1001, 1002, 1003, 1004]
        self.assertEqual(route_btree_page(seps, kids, 7), 1001)
        self.assertEqual(route_btree_page(seps, kids, 20), 1002)
        self.assertEqual(route_btree_page(seps, kids, 50), 1003)
        self.assertEqual(route_btree_page(seps, kids, 95), 1004)


if __name__ == "__main__":
    unittest.main()
