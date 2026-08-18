from tree_sitter import Node

from app.indexing.parsers.tree_sitter.adapters.base_adapter import BaseAdapter
from app.models.symbol import Symbol


class PythonAdapter(BaseAdapter):

    def extract(
        self,
        root: Node,
        code: str,
        path: str,
    ) -> list[Symbol]:

        symbols: list[Symbol] = []

        self._extract(
            node=root,
            code=code,
            path=path,
            symbols=symbols,
            parent_class=None,
        )

        return symbols

    def _extract(
        self,
        node: Node,
        code: str,
        path: str,
        symbols: list[Symbol],
        parent_class: str | None,
    ):

        if node.type == "class_definition":

            class_name = self._identifier(node)

            symbols.append(
                Symbol(
                    name=class_name,
                    qualified_name=class_name,
                    symbol_type="class",
                    parent=None,
                    language="python",
                    path=path,
                    start_line=node.start_point.row + 1,
                    end_line=node.end_point.row + 1,
                    code=code[node.start_byte:node.end_byte],
                )
            )

            for child in node.children:
                self._extract(
                    child,
                    code,
                    path,
                    symbols,
                    class_name,
                )

            return

        elif node.type == "function_definition":

            function_name = self._identifier(node)

            is_method = parent_class is not None

            symbols.append(
                Symbol(
                    name=function_name,
                    qualified_name=(
                        f"{parent_class}.{function_name}"
                        if is_method
                        else function_name
                    ),
                    symbol_type=(
                        "method"
                        if is_method
                        else "function"
                    ),
                    parent=parent_class,
                    language="python",
                    path=path,
                    start_line=node.start_point.row + 1,
                    end_line=node.end_point.row + 1,
                    code=code[node.start_byte:node.end_byte],
                )
            )

        for child in node.children:
            self._extract(
                child,
                code,
                path,
                symbols,
                parent_class,
            )

    def _identifier(
        self,
        node: Node,
    ) -> str:

        for child in node.children:

            if child.type == "identifier":
                return child.text.decode()

        return ""