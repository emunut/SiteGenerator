from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    """
    Takes a list of TextNodes, searches for a delimiter, 
    and splits text nodes into new, specialized text nodes.
    """
    new_nodes = []
    
    for old_node in old_nodes:
        # Only process TextType.TEXT, ignore others (e.g., CODE, BOLD)
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
            
        split_nodes = []
        sections = old_node.text.split(delimiter)
        
        # If an odd number of sections is returned, the delimiters 
        # were not properly matched.
        if len(sections) % 2 == 0:
            raise ValueError(f"Invalid markdown: Missing closing delimiter '{delimiter}'")
            
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            
            # Even index: Original text (TextType.TEXT)
            # Odd index: Delimited text (e.g., TextType.CODE)
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
                
        new_nodes.extend(split_nodes)
        
    return new_nodes
