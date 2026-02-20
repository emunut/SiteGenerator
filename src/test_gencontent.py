class TestExtractTitle(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_with_leading_spaces(self):
        self.assertEqual(extract_title("   #   Leading and trailing   "), "Leading and trailing")

    def test_multiline(self):
        md = """# First Title
Some content
## Subtitle
# Another H1"""
        # should return the first H1 only
        self.assertEqual(extract_title(md), "First Title")

    def test_not_h1(self):
        md = "## Not an H1\n#NotAH1Line"  # second line doesn't have space after #
        # first line is not H1, second line has no space but still considered H1 by our regex,
        # because we allow optional space after #; to demonstrate non-h1 case use no single-hash lines
        md2 = "## Subtitle\n### Smaller"
        with self.assertRaises(ValueError):
            extract_title(md2)

    def test_empty_title(self):
        # an H1 with no text should return empty string
        self.assertEqual(extract_title("#   "), "")
