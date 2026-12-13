import unittest
from home_security.engine import ForwardChainingEngine, build_default_knowledge_base
from home_security.scenarios import SCENARIOS


class ForwardChainingTests(unittest.TestCase):
    def setUp(self):
        self.engine = ForwardChainingEngine(build_default_knowledge_base())

    def test_knowledge_base_minimums(self):
        kb = build_default_knowledge_base()
        self.assertGreaterEqual(len(kb.symbols), 10)
        self.assertGreaterEqual(len(kb.rules), 8)

    def test_all_clear(self):
        facts, _, _ = self.engine.infer(SCENARIOS["all_clear"]["facts"])
        self.assertNotIn("alarm_triggered", facts)
        self.assertNotIn("notify_owner", facts)

    def test_intrusion(self):
        facts, _, _ = self.engine.infer(SCENARIOS["intrusion_attempt"]["facts"])
        for expected in SCENARIOS["intrusion_attempt"]["expected"]:
            self.assertIn(expected, facts)

    def test_fire(self):
        facts, _, _ = self.engine.infer(SCENARIOS["fire_detection"]["facts"])
        for expected in SCENARIOS["fire_detection"]["expected"]:
            self.assertIn(expected, facts)

    def test_false_positive(self):
        facts, _, _ = self.engine.infer(SCENARIOS["false_positive"]["facts"])
        self.assertIn("false_positive", facts)
        self.assertNotIn("alarm_triggered", facts)

    def test_unknown_fact_rejected(self):
        with self.assertRaises(ValueError):
            self.engine.infer({"unknown_sensor"})


if __name__ == "__main__":
    unittest.main()
