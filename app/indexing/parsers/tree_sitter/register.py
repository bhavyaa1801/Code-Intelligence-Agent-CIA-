from dataclasses import dataclass

from tree_sitter import Language
import tree_sitter_python

from app.indexing.parsers.tree_sitter.adapters.base_adapter import BaseAdapter
from app.indexing.parsers.tree_sitter.adapters.python_adaptor import PythonAdapter


@dataclass(frozen=True)
class LanguageConfig:

    language: Language
    adapter: BaseAdapter


LANGUAGE_REGISTRY = {

    "python": LanguageConfig(
        language=Language(tree_sitter_python.language()),
        adapter=PythonAdapter(),
    ),


}
