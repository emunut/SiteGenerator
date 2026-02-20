class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html method not implemented")

    def props_to_html(self):
        if not self.props:
            return ""
        
        result = ""
        for key, value in self.props.items():
            result += f' {key}="{value}"'
        return result

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")

        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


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
