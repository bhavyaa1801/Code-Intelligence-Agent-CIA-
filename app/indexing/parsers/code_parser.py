from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import BaseNode, Document

from app.indexing.parsers.base_parser import BaseParser
from app.indexing.parsers.tree_sitter_python import TreeSitterPythonParser
from app.indexing.symbol_mapper import SymbolMapper


class CodeParser(BaseParser):

    def __init__(self):

        self.python_parser = TreeSitterPythonParser()

        self.splitter = SentenceSplitter(
            chunk_size=512,
            chunk_overlap=50,
        )

    def parse(
        self,
        document: Document,
    ) -> list[BaseNode]:

        language = document.metadata.get("language", "").lower()
        path = document.metadata.get("path", "")

        print(type(document))
        print(document.text[:100])
        print(document.metadata)
        
        if language == "python":

            print("Before TreeSitter")


            symbols = self.python_parser.parse(
                code=document.text,
                path=path,
            )
            print("TreeSitter returned:", len(symbols))

            print("Before SymbolMapper")
 
            nodes = SymbolMapper.to_nodes(symbols)

            print("After SymbolMapper:", len(nodes))

            return nodes
            return SymbolMapper.to_nodes(symbols)

        return self.splitter.get_nodes_from_documents([document])