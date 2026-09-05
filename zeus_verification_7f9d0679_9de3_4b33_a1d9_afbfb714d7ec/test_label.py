import unittest

from label import label_input


class LabelInputTest(unittest.TestCase):
    def test_preserves_nonempty_input(self):
        self.assertEqual(label_input("sample"), "7f9d0679-9de3-4b33-a1d9-afbfb714d7ec:sample")

    def test_preserves_empty_input(self):
        self.assertEqual(label_input(""), "7f9d0679-9de3-4b33-a1d9-afbfb714d7ec:")

    def test_preserves_whitespace(self):
        self.assertEqual(label_input(" "), "7f9d0679-9de3-4b33-a1d9-afbfb714d7ec: ")


if __name__ == "__main__":
    unittest.main()
