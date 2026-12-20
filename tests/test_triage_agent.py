import unittest
from triage_agent.agent import DATA, load_events, run


class AgentTests(unittest.TestCase):
    events = load_events(DATA)
    tools = [{"tool": "timeline"}, {"tool": "counts"}]
    refs = ["P01", "P02", "P03", "P04", "P05", "P06"]
    draft = dict(tool="draft", evidence=refs, next="verify_user")

    def test_both_orders(self):
        for steps in (self.tools, self.tools[::-1]):
            result = run(self.events, "P06", steps + [self.draft])
            self.assertEqual(result["status"], "awaiting_human_review")

    def test_partial(self):
        self.assertEqual(run(self.events, "P06", self.tools[:1])["status"], "awaiting_action")

    def test_invalid_steps(self):
        for steps in ([self.draft], self.tools * 2, [{"tool": "delete"}], self.tools[:1] * 2):
            with self.assertRaises(ValueError):
                run(self.events, "P06", steps)

    def test_bad_citations(self):
        for refs in (self.refs[:-1], self.refs + ["P01"], self.refs[:-1] + ["A06"]):
            with self.assertRaises(ValueError):
                run(self.events, "P06", self.tools + [dict(self.draft, evidence=refs)])

    def test_unknown_case(self):
        with self.assertRaises(ValueError):
            run(self.events, "N05", [])
