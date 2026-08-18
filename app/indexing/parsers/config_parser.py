from llama_index.core.schema import Document

from app.indexing.parsers.base_parser import BaseParser


class ConfigParser(BaseParser):

    def parse(self, document: Document):
        print("ConfigParser called for:", document.metadata["path"])
        return []