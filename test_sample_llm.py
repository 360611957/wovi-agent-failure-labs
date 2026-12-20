import unittest
from sample_llm_temperature_rag import (
    answer_or_abstain,
    pick_top_token,
    retrieve_best_note,
)


class TestSampleLlmMechanics(unittest.TestCase):
    def test_picks_highest_probability_token(self) -> None:
        cands = [("Lyon", 4), ("Paris", 94), ("Atlantis", 2)]
        self.assertEqual(pick_top_token(cands), "Paris")

    def test_abstains_when_certainty_below_floor(self) -> None:
        self.assertEqual(answer_or_abstain("Tokyo", 91, 60), "Tokyo")
        self.assertEqual(
            answer_or_abstain("FakeBook 1998", 24, 60),
            "UNSURE_ASK_CLARIFICATION",
        )

    def test_open_book_rag_retrieves_matching_reference(self) -> None:
        docs = [
            ("shipping_faq.md", ["shipping", "carrier", "package"]),
            ("refund_policy.md", ["refund", "window", "14", "days"]),
        ]
        self.assertEqual(
            retrieve_best_note(["refund", "window", "days"], docs),
            "refund_policy.md",
        )
        self.assertEqual(retrieve_best_note(["quantum", "laser"], docs), "NO_MATCH")


if __name__ == "__main__":
    unittest.main()
