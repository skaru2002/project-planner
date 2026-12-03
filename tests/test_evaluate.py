import json
import tempfile
import unittest
from pathlib import Path

from evaluate import compare, prompt, read_cases


class FixtureTests(unittest.TestCase):
    def test_all_cases_valid(self):
        cases = read_cases()
        self.assertGreaterEqual(len(cases), 16)
        self.assertEqual(len({c["id"] for c in cases}), len(cases))

    def test_duplicate_case_rejected(self):
        case = read_cases()[0]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "cases.json"
            p.write_text(json.dumps([case, case]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                read_cases(p)

    def test_prompts_do_not_serialize_expected_answers(self):
        for case in read_cases():
            with self.subTest(case=case["id"]):
                self.assertIn(case["input"], prompt(case))
                self.assertNotIn(json.dumps(case["expected"], ensure_ascii=False), prompt(case))


class EvaluatorTests(unittest.TestCase):
    def setUp(self):
        self.case = {"expected":{"ready":False,"stale":["D-002","REQ-001"]},"ordered_fields":[]}

    def test_equivalent_unordered_ids(self):
        self.assertEqual([], compare(self.case, {"ready":False,"stale":["REQ-001","D-002"]}))

    def test_wrong_gate_fails(self):
        self.assertTrue(compare(self.case, {"ready":True,"stale":["D-002","REQ-001"]}))

    def test_missing_descendant_fails(self):
        self.assertTrue(compare(self.case, {"ready":False,"stale":["D-002"]}))

    def test_extra_descendant_fails(self):
        self.assertTrue(compare(self.case, {"ready":False,"stale":["D-002","REQ-001","D-003"]}))

    def test_duplicate_descendant_fails(self):
        self.assertTrue(compare(self.case, {"ready":False,"stale":["D-002","REQ-001","D-002"]}))

    def test_missing_and_unexpected_fields_fail(self):
        self.assertEqual(2, len(compare(self.case, {"ready":False,"extra":[] })))

    def test_boolean_not_integer(self):
        self.assertTrue(compare(self.case, {"ready":0,"stale":["D-002","REQ-001"]}))

    def test_ordered_arrays(self):
        case = {"expected":{"order":["state","docs"]},"ordered_fields":["order"]}
        self.assertTrue(compare(case, {"order":["docs","state"]}))
        self.assertEqual([], compare(case, {"order":["state","docs"]}))

    def test_malformed_output(self):
        self.assertTrue(compare(self.case, None))


if __name__ == "__main__":
    unittest.main()
