from pathlib import Path

from tree_sitter import Language, Parser
import tree_sitter_python


PYTHON_LANGUAGE = Language(tree_sitter_python.language())
parser = Parser(PYTHON_LANGUAGE)


file_path = Path(__file__).parent / "sample.py"

code = file_path.read_text()

tree = parser.parse(code.encode())

root = tree.root_node


symbols = []


def get_identifier(node):
    """Return the identifier of a class/function node."""

    for child in node.children:
        if child.type == "identifier":
            return child.text.decode()

    return ""


def extract(node, parent_class=None):


    if node.type == "class_definition":

        class_name = get_identifier(node)

        symbols.append(
            {
                "name": class_name,
                "qualified_name": class_name,
                "symbol_type": "class",
                "parent": None,
                "language": "python",
                "path": file_path.name,
                "start_line": node.start_point.row + 1,
                "end_line": node.end_point.row + 1,
                "code": code[node.start_byte:node.end_byte],
            }
        )

        # Continue traversal remembering current class
        for child in node.children:
            extract(child, parent_class=class_name)

        return


    elif node.type == "function_definition":

        function_name = get_identifier(node)

        is_method = parent_class is not None

        symbols.append(
            {
                "name": function_name,
                "qualified_name": (
                    f"{parent_class}.{function_name}"
                    if is_method
                    else function_name
                ),
                "symbol_type": (
                    "method"
                    if is_method
                    else "function"
                ),
                "parent": parent_class,
                "language": "python",
                "path": file_path.name,
                "start_line": node.start_point.row + 1,
                "end_line": node.end_point.row + 1,
                "code": code[node.start_byte:node.end_byte],
            }
        )

    for child in node.children:
        extract(child, parent_class)


# Start traversal
extract(root)


for symbol in symbols:

    print("=" * 80)

    print(f"Name           : {symbol['name']}")
    print(f"Qualified Name : {symbol['qualified_name']}")
    print(f"Type           : {symbol['symbol_type']}")
    print(f"Parent         : {symbol['parent']}")
    print(f"Language       : {symbol['language']}")
    print(f"Path           : {symbol['path']}")
    print(f"Lines          : {symbol['start_line']} - {symbol['end_line']}")

    print("\nCode:\n")
    print(symbol["code"])

print("=" * 80)