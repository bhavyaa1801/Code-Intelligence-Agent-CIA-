from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import BaseNode, Document

from app.indexing.parsers.base_parser import BaseParser
from app.indexing.parsers.tree_sitter.tree_sitter_parser import TreeSitterParser
from app.indexing.parsers.tree_sitter.register import LANGUAGE_REGISTRY
from app.indexing.symbol_mapper import SymbolMapper


class CodeParser(BaseParser):

    def __init__(self):

        self.splitter = SentenceSplitter(
            chunk_size=512,
            chunk_overlap=50,
        )

    def parse(
        self,
        document: Document,
    ) -> list[BaseNode]:

        language = document.metadata.get("language", "").lower()

        config = LANGUAGE_REGISTRY.get(language)

         # Language not supported yet
         
        if config is None:
            return self.splitter.get_nodes_from_documents([document])

        parser = TreeSitterParser(config.language)

        root = parser.parse(document.text)

        symbols = config.adapter.extract(
            root=root,
            code=document.text,
            path=document.metadata["path"],
        )

        return SymbolMapper.to_nodes(symbols)