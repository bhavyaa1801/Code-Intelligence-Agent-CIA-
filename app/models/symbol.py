from dataclasses import dataclass


@dataclass
class Symbol:
    name: str
    qualified_name: str
    symbol_type: str

    parent: str | None

    language: str
    path: str

    start_line: int
    end_line: int

    code: str