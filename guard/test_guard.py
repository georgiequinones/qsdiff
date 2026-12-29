import json, pathlib, unittest
from samlq_guard import read_redirect_query, Ambiguous
CASES = json.loads((pathlib.Path(__file__).parent.parent / "cases.json").read_text())

class T(unittest.TestCase):
    def test_every_ambiguous_case_rejected(self):
        for c in CASES:
            with self.subTest(c["id"]), self.assertRaises(Ambiguous):
                read_redirect_query(c["q"] + "&SigAlg=x&Signature=y")
    def test_clean_query_signed_bytes_match_read_bytes(self):
        vals, signed = read_redirect_query("?SAMLResponse=AA%2BA&RelayState=r&SigAlg=s&Signature=sig&utm=1")
        self.assertEqual(vals["SAMLResponse"], "AA+A")
        self.assertEqual(signed, "SAMLResponse=AA%2BA&RelayState=r&SigAlg=s")
    def test_both_message_types_rejected(self):
        with self.assertRaises(Ambiguous):
            read_redirect_query("SAMLRequest=a&SAMLResponse=b")

if __name__ == "__main__":
    unittest.main()
