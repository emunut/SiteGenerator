import unittest
from htmlnode import ParentNode, LeafNode

# Assuming these classes are imported from your module
# from your_module import ParentNode, LeafNode

class TestParentNode(unittest.TestCase):

    # --- Provided Examples ---
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    # --- Edge Case: No Children ---
    def test_to_html_no_children(self):
        parent_node = ParentNode("div", [])
        # Should render tag but no content
        self.assertEqual(parent_node.to_html(), "<div></div>")

    def test_to_html_no_children_with_props(self):
        parent_node = ParentNode("div", [], {"class": "empty"})
        self.assertEqual(parent_node.to_html(), '<div class="empty"></div>')

    # --- Edge Case: Multiple Children & Nesting ---
    def test_to_html_multiple_children(self):
        node = ParentNode("div", [
            LeafNode("b", "Bold"),
            LeafNode("i", "Italic"),
            LeafNode(None, "Raw Text")
        ])
        self.assertEqual(node.to_html(), "<div><b>Bold</b><i>Italic</i>Raw Text</div>")

    def test_to_html_mixed_nested_nodes(self):
        node = ParentNode("div", [
            ParentNode("p", [
                LeafNode("b", "Bolded"),
                LeafNode(None, " text"),
            ]),
            LeafNode("span", "span text")
        ])
        self.assertEqual(
            node.to_html(),
            "<div><p><b>Bolded</b> text</p><span>span text</span></div>"
        )

    # --- Edge Case: Attributes (Props) ---
    def test_to_html_with_props(self):
        node = ParentNode("a", [LeafNode(None, "Click me")], {"href": "https://google.com", "target": "_blank"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://google.com" target="_blank">Click me</a>'
        )

    # --- Edge Case: Error Handling (Assumption) ---
    def test_to_html_missing_tag(self):
        # ParentNode should ideally raise an error if tag is missing
        with self.assertRaises(ValueError):
            node = ParentNode(None, [LeafNode(None, "text")])
            node.to_html()

    def test_to_html_missing_children(self):
        # ParentNode should raise an error if children is None or not provided
        with self.assertRaises(ValueError):
            node = ParentNode("div", None)
            node.to_html()

if __name__ == "__main__":
    unittest.main()
