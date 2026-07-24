# CIA - Sprint 4 Planning

## Goal

Transform CIA from a simple Repository RAG into a Repository Intelligence Engine.

Current Status:

Repository
    ↓
Scanner
    ↓
Filter
    ↓
Classifier
    ↓
DocumentBuilder
    ↓
RepositoryNodeParser
    ↓
Tree-sitter (Python)
    ↓
Symbols
    ↓
SymbolMapper
    ↓
Vector Index
    ↓
Retriever
    ↓
Gemini

Tree-sitter integration is complete.
Next sprint focuses on:
1. Multi-language parsing
2. Retrieval Intelligence

---

# Team Division

## Developer 1 (Bhavya)

### Module Ownership

Responsible for everything BEFORE SymbolMapper.

Repository
    ↓
DocumentBuilder
    ↓
RepositoryNodeParser
    ↓
Tree-sitter
    ↓
Language Adapters
    ↓
Symbols

### Sprint Tasks

## Task 1 — Generic Tree-sitter Architecture

Current:

TreeSitterPythonParser

Refactor into:

tree_sitter/
│
├── tree_sitter_parser.py
├── registry.py
│
└── adapters/
    ├── base_adapter.py
    ├── python_adapter.py
    ├── javascript_adapter.py
    ├── go_adapter.py

Goal:

Remove language-specific logic from CodeParser.

---

## Task 2 — Language Registry

Implement registry:

{
    "python": PythonAdapter(),
    "javascript": JavascriptAdapter(),
    "go": GoAdapter(),
}

CodeParser should never know language-specific implementation.

---

## Task 3 — Multi-language Support

Current

✅ Python

Add

□ JavaScript
□ TypeScript
□ Go

Future

□ Java
□ C#
□ Rust
□ C++

---

## Task 4 — Better Symbol Extraction

Current Symbol

- name
- qualified_name
- parent
- code

Future

- imports
- docstring
- decorators
- parameters
- return type
- visibility
- namespace/module

Tree-sitter should produce richer Symbols.

---

## Deliverables

✓ Generic Tree-sitter framework

✓ Language Registry

✓ Multi-language support

✓ Rich Symbol objects

---

# Developer 2 (anshika)

### Module Ownership

Responsible for everything AFTER Symbols.

Symbols
    ↓
SymbolMapper
    ↓
Embedding
    ↓
Retriever
    ↓
Prompt Builder
    ↓
Gemini

Must NOT modify parser architecture.

---

## Task 1 — Improve SymbolMapper

Current

Only raw code is embedded.

Improve node representation:

--------------------------------

Symbol Name

Qualified Name

Type

Parent

Language

File

Lines

Source Code

--------------------------------

Goal:

Generate richer semantic embeddings.

---

## Task 2 — Improve Prompt Builder

Current Prompt

Context

Question

Improve to

Repository Name

Relevant Symbols

Relevant Files

Relevant Classes

Relevant Methods

Question

Goal:

Provide Gemini with structured repository context.

---

## Task 3 — Hybrid Retrieval

Current

Vector Search only

Implement

Vector Search

+

BM25

+

Metadata Filters

Merge all results.

Goal:

Higher retrieval accuracy.

---

## Task 4 — Metadata Retrieval

Use metadata already available.

Examples

language

path

parent

qualified_name

symbol_type

file_type

Allow filtering before vector search.

Example

Question

"Show all Python methods inside RepositoryManager"

↓

Metadata Filter

↓

Vector Search

↓

Final Context

---

## Task 5 — Retrieval Benchmark

Create evaluation dataset.

Questions

Where is login implemented?

Explain GenerateService.

How does authentication work?

Which file initializes ChromaDB?

Where is PromptBuilder implemented?

Measure

- Correct file retrieved
- Correct symbol retrieved
- Final answer quality

Goal

Track retrieval improvements across versions.

---

## Deliverables

✓ Better SymbolMapper

✓ Better PromptBuilder

✓ Hybrid Retrieval

✓ Metadata-aware Retrieval

✓ Retrieval Benchmark

---

# Shared Contract

Both developers communicate ONLY through Symbol.

Symbol

↓

SymbolMapper

Parser team owns everything before Symbol.

Retrieval team owns everything after Symbol.

Avoid changing Symbol structure without discussion.

---

# Git Branches

Developer 1

feature/tree-sitter-framework

Developer 2

feature/retrieval-engine

Merge only after sprint completion.

---

# Sprint Success Criteria

✓ Python Tree-sitter remains functional

✓ JavaScript supported

✓ Generic Tree-sitter architecture complete

✓ Better repository embeddings

✓ Hybrid Retrieval implemented

✓ Metadata-aware search working

✓ Repository question answering noticeably improved