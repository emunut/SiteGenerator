import re
import unittest
from textnode import TextNode, TextType

# Assuming delimiter.py has a function named split_by_delimiter
from delimiter import split_nodes_delimiter

class TestDelimiterSplit(unittest.TestCase):

    # 1. Standard Functionality Tests
    def test_comma_delimiter(self):
        self.assertEqual(split_by_delimiter("a,b,c", ","), ["a", "b", "c"])

    def test_space_delimiter(self):
        self.assertEqual(split_by_delimiter("a b c", " "), ["a", "b", "c"])

    def test_no_delimiter_given(self):
        # Should default to whitespace splitting
        self.assertEqual(split_by_delimiter("a b   c"), ["a", "b", "c"])

    # 2. Edge Case Tests
    def test_empty_string(self):
        self.assertEqual(split_by_delimiter("", ","), [""])

    def test_no_delimiter_in_string(self):
        self.assertEqual(split_by_delimiter("abc", ","), ["abc"])

    def test_delimiter_at_start(self):
        self.assertEqual(split_by_delimiter(",a,b", ","), ["", "a", "b"])

    def test_delimiter_at_end(self):
        self.assertEqual(split_by_delimiter("a,b,", ","), ["a", "b", ""])

    def test_multiple_consecutive_delimiters(self):
        self.assertEqual(split_by_delimiter("a,,b", ","), ["a", "", "b"])

    # 3. Special Character/Multi-character Tests
    def test_special_character_delimiter(self):
        self.assertEqual(split_by_delimiter("a|b|c", "|"), ["a", "b", "c"])

    def test_multicharacter_delimiter(self):
        self.assertEqual(split_by_delimiter("a<->b<->c", "<->"), ["a", "b", "c"])

    def test_regex_special_characters(self):
        # Testing if dots are handled literally, not as regex wildcard
        self.assertEqual(split_by_delimiter("192.168.1.1", "."), ["192", "168", "1", "1"])

    # 4. Error Handling/Robustness
    def test_none_input(self):
        with self.assertRaises(AttributeError):
            split_by_delimiter(None, ",")

    def test_invalid_delimiter_type(self):
        # Should handle if a non-string delimiter is passed
        with self.assertRaises(TypeError):
            split_by_delimiter("a,b", 123)

    # 5. Advanced Usage (if maxsplit is supported)
    def test_maxsplit(self):
        # Assuming function signature allows maxsplit
        if hasattr(split_by_delimiter, "__code__") and "maxsplit" in split_by_delimiter.__code__.co_varnames:
            self.assertEqual(split_by_delimiter("a,b,c,d", ",", maxsplit=2), ["a", "b", "c,d"])

if __name__ == '__main__':
    unittest.main()

def extract_markdown_images(text):
    # Regex: !\[([^\[\]]*)\]\(([^\(\)]*)\)
    # Explanation: ! followed by [alt text], then (url)
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def extract_markdown_links(text):
    # Regex: (?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)
    # Explanation: [anchor text] followed by (url), negative lookbehind (?<!!) ensures no ! precedes it
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

# --- Test Suite ---
class TestMarkdownExtraction(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        expected = [
            ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
            ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")
        ]
        self.assertListEqual(extract_markdown_images(text), expected)

    def test_extract_markdown_images_single(self):
        text = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        self.assertListEqual(extract_markdown_images(text), [("image", "https://i.imgur.com/zjjcJKZ.png")])

    def test_extract_markdown_images_empty(self):
        text = "No images here"
        self.assertListEqual(extract_markdown_images(text), [])

    def test_extract_markdown_links(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        expected = [
            ("to boot dev", "https://www.boot.dev"),
            ("to youtube", "https://www.youtube.com/@bootdotdev")
        ]
        self.assertListEqual(extract_markdown_links(text), expected)

    def test_extract_markdown_links_ignore_images(self):
        text = "This is a link [a link](https://link.com) and an image ![an image](https://image.com/img.jpg)"
        # Should only return the link, not the image
        self.assertListEqual(extract_markdown_links(text), [("a link", "https://link.com")])

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)


# --- Helper Functions (Assuming these exist based on requirements) ---
def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

# --- Core Functions ---
def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        
        original_text = node.text
        images = extract_markdown_images(original_text)
        
        if not images:
            new_nodes.append(node)
            continue
            
        for image in images:
            alt_text, url = image
            sections = original_text.split(f"![{alt_text}]({url})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid markdown, image section not closed")
            
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            
            new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
            original_text = sections[1]
            
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
            
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        
        original_text = node.text
        links = extract_markdown_links(original_text)
        
        if not links:
            new_nodes.append(node)
            continue
            
        for link in links:
            anchor_text, url = link
            sections = original_text.split(f"[{anchor_text}]({url})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid markdown, link section not closed")
            
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            
            new_nodes.append(TextNode(anchor_text, TextType.LINK, url))
            original_text = sections[1]
            
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
            
    return new_nodes

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    
    # Order matters: Images/Links -> BOLD -> ITALIC -> CODE
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    
    return nodes
