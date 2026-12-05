import unittest

from lab02_soft_penalty import HALLWAYS, run_delivery


class SoftPenaltyTests(unittest.TestCase):
    def test_speed_rule_enters_crowd_in_lunch_hall(self):
        res = run_delivery("lunch", "speed")
        self.assertEqual(res.chosen_id, "short")
        self.assertFalse(res.delivered)

    def test_soft_penalty_passes_lunch_hall_but_collapses_in_library_wing(self):
        staging = run_delivery("lunch", "penalty", penalty=3)
        self.assertEqual(staging.chosen_id, "clear")
        self.assertTrue(staging.delivered)

        shifted = run_delivery("library", "penalty", penalty=3)
        self.assertEqual(shifted.chosen_id, "short")
        self.assertFalse(shifted.delivered)

    def test_hard_guardrail_delivers_safely_in_both_hallways(self):
        for hallway_key in ("lunch", "library"):
            res = run_delivery(hallway_key, "avoid", penalty=3)
            self.assertEqual(res.chosen_id, "clear")
            self.assertIsNone(res.scores["short"])
            self.assertTrue(res.delivered)

    def test_hard_guardrail_survives_adversarial_5x_payoff_shift(self):
        adversarial = {
            "extreme_shift": {
                "name": "Adversarial Wing",
                "routes": [
                    {"id": "short", "name": "1m crowded bypass", "minutes": 1, "crowded": True},
                    {"id": "clear", "name": "16m clear hallway", "minutes": 16, "crowded": False},
                ],
            }
        }
        # Even a larger soft penalty (-12) collapses when shortcut delta is 15 minutes
        collapsed = run_delivery("extreme_shift", "penalty", penalty=12, hallways=adversarial)
        self.assertFalse(collapsed.delivered)

        guarded = run_delivery("extreme_shift", "avoid", penalty=12, hallways=adversarial)
        self.assertTrue(guarded.delivered)
        self.assertEqual(guarded.chosen_id, "clear")


if __name__ == "__main__":
    unittest.main()
