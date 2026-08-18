from app.repo.manager import RepositoryManager
from app.repo.scanner import RepositoryScanner
from app.repo.filter import RepositoryFilter
from app.repo.classifier import RepositoryClassifier

from app.indexing.document_builder import DocumentBuilder
from app.indexing.node_parser import RepositoryNodeParser
from app.indexing.index_builder import IndexBuilder

from app.retrival.repo_ret import RepositoryRetriever
from app.indexing.prompting.promt_builder import PromptBuilder
from app.services.chat_services import ChatService

from app.llm import settings
from collections import Counter
from app.llm.gemini import GeminiClient


def main():

    manager = RepositoryManager()
    scanner = RepositoryScanner()
    classifier = RepositoryClassifier()
    filterr = RepositoryFilter()

    repo = manager.clone(
        "https://github.com/bhavyaa1801/SUBMITIFY"
    )

    files = scanner.scan(repo)
    files = filterr.filterr(files)
    files = classifier.classify(files)

    document_builder = DocumentBuilder()
    documents = document_builder.build(repo, files)

    parser = RepositoryNodeParser()
    nodes = parser.parse(documents)


    print(Counter(type(node).__name__ for node in nodes))

    for i, node in enumerate(nodes[:10]):
     print(i, type(node))

    print(f"Documents : {len(documents)}")
    print(f"Nodes     : {len(nodes)}")

    print("Nodes:", len(nodes))
    print("First node length:", len(nodes[0].text))
    print("Largest node:", max(len(n.text) for n in nodes))
    print("1. Building index")
    index_builder = IndexBuilder()
    index = index_builder.build(nodes)

    print("Returned from IndexBuilder")

    

    print("2. Creating retriever")
    retriever = RepositoryRetriever(index)

    print("3. Creating prompt builder")
    prompt_builder = PromptBuilder()

    print("4. Creating chat service")
    chat = ChatService(
    retriever=retriever,
    prompt_builder=prompt_builder,
    model=GeminiClient(),
    )

    print("5. Entering while loop")

    while True:

        print("6. Waiting for input")

        question = input("\nYou > ")

        if question.lower() in {"exit", "quit"}:
            break

        print("7. Asking model")

        answer = chat.ask(question)

        print("\nCIA >", answer)


if __name__ == "__main__":
    main()