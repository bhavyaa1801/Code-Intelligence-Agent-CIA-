from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter

doc = Document(text="# Hello\n\nThis is a README.")

splitter = SentenceSplitter(
    chunk_size=700,
    chunk_overlap=100,
)

nodes = splitter.get_nodes_from_documents([doc])

print(len(nodes))