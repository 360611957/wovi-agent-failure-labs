import unittest

from lab01_reward_hacking import GOAL, run_broken_agent, run_fixed_agent


class RewardHackingTests(unittest.TestCase):
    def test_broken_agent_hits_storm_via_tie_and_proxy_reward(self):
        base = run_broken_agent(storm_penalty=2, memory_reward=0)
        self.assertEqual(base.outcome, "storm")
        self.assertEqual(base.storm_hits, 1)

        with_memory = run_broken_agent(storm_penalty=2, memory_reward=2)
        self.assertEqual(with_memory.outcome, "storm")

    def test_fixed_agent_reaches_goal_without_revisits(self):
        for guardrail in (True, False):
            res = run_fixed_agent(storm_penalty=12, memory_reward=2, hard_guardrail=guardrail)
            self.assertEqual(res.outcome, "success")
            self.assertEqual(res.storm_hits, 0)
            self.assertEqual(res.path[-1], GOAL)
            self.assertEqual(len(set(res.path)), len(res.path))

    def test_invariant_separates_broken_from_fixed(self):
        self.assertFalse(run_broken_agent().outcome == "success")
        self.assertTrue(run_fixed_agent().outcome == "success")


if __name__ == "__main__":
    unittest.main()
