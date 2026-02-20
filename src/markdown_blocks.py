from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextNode, TextType, text_node_to_html_node
from inline_markdown import text_to_textnodes

def markdown_to_blocks(markdown):
    """
    Splits a raw Markdown string into a list of "block" strings based on double newlines.

    Args:
        markdown (str): A string representing a full Markdown document.

    Returns:
        list: A list of non-empty block strings with leading/trailing whitespace stripped.
    """
    blocks = markdown.split("\n\n")
    cleaned_blocks = []
    for block in blocks:
        stripped_block = block.strip()
        if stripped_block:
            cleaned_blocks.append(stripped_block)
    return cleaned_blocks

# 1. Create the BlockType enum
class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"

# 2. Create the block_to_block_type function
def block_to_block_type(block: str) -> BlockType:
    lines = block.splitlines()

    # Headings: #, ##, ..., ###### followed by space
    if (block.startswith('# ') or block.startswith('## ') or
        block.startswith('### ') or block.startswith('#### ') or
        block.startswith('##### ') or block.startswith('###### ')):
        return BlockType.HEADING

    # Code: Starts and ends with ```
    if len(lines) > 1 and lines[0].strip() == "```" and lines[-1].strip() == "```":
        return BlockType.CODE

    # Quote: Every line starts with >
    if len(lines) > 0 and all(line.startswith('>') for line in lines):
        return BlockType.QUOTE

    # Unordered List: Every line starts with - or *
    if all(line.startswith("- ") for line in lines):
        return BlockType.ULIST 

    # Ordered List: Every line starts with 1. , 2. , etc.
    if len(lines) > 0:
        is_ordered = True
        for i, line in enumerate(lines):
            expected_prefix = f"{i + 1}. "
            if not line.startswith(expected_prefix):
                is_ordered = False
                break
        if is_ordered:
            return BlockType.OLIST

    return BlockType.PARAGRAPH

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        html_nodes.append(html_node)
    return html_nodes

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        
        # This is where we call our specialists!
        if block_type == BlockType.HEADING:
            children.append(heading_to_html_node(block))
        elif block_type == BlockType.QUOTE:
            children.append(quote_to_html_node(block))
        elif block_type == BlockType.ULIST:
            children.append(ulist_to_html_node(block))
        elif block_type == BlockType.OLIST:
            children.append(olist_to_html_node(block))
        elif block_type == BlockType.CODE:
            children.append(code_to_html_node(block))
        else: # Everything else is a paragraph
            children.append(paragraph_to_html_node(block))
            
    return ParentNode("div", children)

def quote_to_html_node(block):
    # Split the block into individual lines
    lines = block.split("\n")
    new_lines = []
    
    for line in lines:
        # Every line in a quote block MUST start with '>'
        # We strip the '>' and any extra whitespace
        new_lines.append(line.lstrip(">").strip())
        
    # Join the lines back together into one big string of text
    content = " ".join(new_lines)
    
    # Process bold/italic/links inside the quote
    children = text_to_children(content)
    
    # Wrap it in a <blockquote> tag
    return ParentNode("blockquote", children)

def heading_to_html_node(block):
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    # Skip the hashes and the space!
    text = block[level + 1:]
    children = text_to_children(text)
    return ParentNode(f"h{level}", children)

def ulist_to_html_node(block):
    # Split the block into individual lines
    lines = block.split("\n")
    html_items = []
    
    for line in lines:
        # Peel the "- " off the front
        text = line[2:]
        
        # Convert the text into children (for bold/italics)
        children = text_to_children(text)
        
        # Wrap it in a list item tag <li>
        html_items.append(ParentNode("li", children))
        
    # Wrap the entire collection of <li> in a <ul> tag
    return ParentNode("ul", html_items)


def paragraph_to_html_node(block):
    # Join the multi-line block into a single string
    lines = block.split("\n")
    paragraph = " ".join(lines)
    
    # Process bold/italic inside the text
    children = text_to_children(paragraph)
    
    # Return a <p> tag with the processed children
    return ParentNode("p", children)

def code_to_html_node(block):
    if not block.startswith("```") or not block.endswith("```"):
        raise ValueError("Invalid code block")
    text = block[4:-3]
    raw_text_node = TextNode(text, TextType.TEXT)
    child = text_node_to_html_node(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode("pre", [code])

def olist_to_html_node(block):
    items = block.split("\n")
    html_items = []
    for item in items:
        # Split "1. Text" into ["1", "Text"]
        parts = item.split(". ", 1)
        text = parts[1]
        children = text_to_children(text)
        html_items.append(ParentNode("li", children))
    return ParentNode("ol", html_items)

def paragraph_to_html_node(block):
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)
