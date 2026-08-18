from tree_sitter import Language, Parser, Node


class TreeSitterParser:

    def __init__(self, language: Language):

        self.parser = Parser(language)

    def parse(
        self,
        code: str,
    ) -> Node:

        tree = self.parser.parse(code.encode("utf-8"))

        return tree.root_node