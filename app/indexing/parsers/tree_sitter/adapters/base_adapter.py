from abc import ABC, abstractmethod

from tree_sitter import Node

from app.models.symbol import Symbol


class BaseAdapter(ABC):

    @abstractmethod
    def extract(
        self,
        root: Node,
        code: str,
        path: str,
    ) -> list[Symbol]:
        """
        Convert a Tree-sitter AST into repository Symbols.
        """
        pass