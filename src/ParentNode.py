class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        # tag and children are mandatory, no value argument, props is optional
        super().__init__(tag, None, children, props)

    def to_html(self):
        # 1. Raise error if tag is missing
        if self.tag is None:
            raise ValueError("ParentNode requires a tag")
        
        # 2. Raise error if children are missing
        if self.children is None:
            raise ValueError("ParentNode requires children")
        
        # 3. Recursively generate HTML for children
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
            
        # 4. Return formatted tag with children
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
