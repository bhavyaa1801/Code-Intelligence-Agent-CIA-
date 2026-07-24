from llama_index.core.schema import TextNode

from app.models.symbol import Symbol


class SymbolMapper:

    @staticmethod
    def to_node(symbol: Symbol) -> TextNode:

        text = f"""
Name: {symbol.name}

Qualified Name: {symbol.qualified_name}

Type: {symbol.symbol_type}

Parent: {symbol.parent or "None"}

Language: {symbol.language}

File: {symbol.path}

Lines: {symbol.start_line}-{symbol.end_line}

Source Code:

{symbol.code}
""".strip()

        return TextNode(
            text=text,
            metadata={
                "name": symbol.name,
                "qualified_name": symbol.qualified_name,
                "symbol_type": symbol.symbol_type,
                "parent": symbol.parent,
                "language": symbol.language,
                "path": symbol.path,
                "start_line": symbol.start_line,
                "end_line": symbol.end_line,
            },
        )

    @staticmethod
    def to_nodes(symbols: list[Symbol]):

     print("Mapping", len(symbols), "symbols")

     nodes = []

     for symbol in symbols:
        print("Mapping:", symbol.qualified_name)
        nodes.append(SymbolMapper.to_node(symbol))

     print("Finished mapping")

     return nodes