import unittest

from main import TIP, validate_tip


class EntryTests(unittest.TestCase):
    def test_exact_tip_bytes_length_and_words(self):
        encoded = TIP.encode("utf-8")
        self.assertEqual(
            encoded,
            b"Tip: Your houseplants are not judging you; the one you forgot since March has simply stopped believing in you.",
        )
        self.assertEqual(len(TIP), 110)
        self.assertEqual(len(encoded), 110)
        self.assertEqual(len(TIP.split()), 19)

    def test_gate_accepts_valid_tip(self):
        validate_tip(TIP)

    def test_gate_accepts_character_boundaries(self):
        validate_tip(".")
        validate_tip("a" + " " * 158 + ".")

    def test_gate_rejects_empty_text(self):
        with self.assertRaises(SystemExit):
            validate_tip("")

    def test_gate_rejects_more_than_160_characters(self):
        with self.assertRaises(SystemExit):
            validate_tip("a" * 160 + ".")

    def test_gate_rejects_more_than_25_words(self):
        with self.assertRaises(SystemExit):
            validate_tip("word " * 25 + "word.")

    def test_gate_rejects_multiple_sentences(self):
        with self.assertRaises(SystemExit):
            validate_tip("First sentence. Second sentence.")


if __name__ == "__main__":
    unittest.main()
