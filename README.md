# Terp

Terp is a small interpreter written in Python, built to learn how interpreters work.

## Status

Work in progress. Right now only the tokenizer is done.

| Stage     | Status      |
|-----------|-------------|
| Tokenizer | Done (numbers and symbols) |
| Parser    | Not started |
| Evaluator | Not started |

## Requirements

- Python 3.8 or newer
- No extra packages

## Usage

1. Clone the repo:

   ```bash
   git clone https://github.com/filipphalas/Interpreter.git
   cd Interpreter
   ```

2. Run the tokenizer:

   ```bash
   python tokenizer.py
   ```

   The file ends with a `print(tokenize(...))` line. Change the string inside it to try your own input.

3. Or use it from another Python file:

   ```python
   from tokenizer import tokenize

   print(tokenize("12 + 34 * 2"))
   ```

   Output:

   ```
   [('number', '12'), ('symbol', '+'), ('number', '34'), ('symbol', '*'), ('number', '2')]
   ```

## Supported tokens

| Type   | Examples            |
|--------|---------------------|
| number | `12`, `340`         |
| symbol | `+`, `-`, `*`, `/`, `=` |

Spaces are skipped. Each token is a tuple of `(type, value)`.

## Known limitations

- Decimal numbers, parentheses and variable names are not supported yet.
- A character the tokenizer doesn't know may make it loop forever.

## Planned

1. Parser that builds a tree from the tokens
2. Evaluator that walks the tree and computes results
3. Variables and assignment
