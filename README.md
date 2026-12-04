# Terp

Terp is a small interpreter written in Python, built to learn how interpreters work. It reads a line of math, turns it into a tree, and computes the answer.

## Status

Terp works as a calculator with an interactive prompt (REPL). Variables are next.

| Stage      | File           | Status |
|------------|----------------|--------|
| Tokenizer  | `tokenizer.py` | Done: numbers and symbols |
| Parser     | `parser.py`    | Done: operator precedence, unary minus, parentheses |
| Evaluator  | `evaluator.py` | Done: walks the tree and computes the result |
| REPL       | `main.py`      | Done: interactive prompt with error messages |
| Variables  |                | Planned |

## Videos

Video walkthroughs of how Terp is built are coming soon.

<!--
When a video is published, delete the "coming soon" line above, remove the
comment markers around the block below, and replace VIDEO_ID with the part
of the YouTube link after "v=" (for https://www.youtube.com/watch?v=abc123 it is abc123).

[![Building an interpreter in Python](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)

More videos:

- [Part 1: Tokenizer](https://www.youtube.com/watch?v=VIDEO_ID)
- [Part 2: Parser](https://www.youtube.com/watch?v=VIDEO_ID)
- [Part 3: Evaluator](https://www.youtube.com/watch?v=VIDEO_ID)
-->

## How it works

```mermaid
flowchart LR
    S["Source text<br/>12 + 34 * 2"] --> T["Tokenizer"]
    T -->|"tokens"| P["Parser"]
    P -->|"syntax tree"| E["Evaluator"]
    E --> R["Result<br/>80.0"]
```

1. **Tokenizer:** reads the text one character at a time and labels each piece as a number or a symbol.
2. **Parser:** a recursive descent parser built from a context-free grammar. It arranges the tokens into a tree that respects operator precedence.
3. **Evaluator:** walks the tree from the bottom up and computes the value.

### Example: `12 + 34 * 2`

Tokens:

```
[('number', '12'), ('symbol', '+'), ('number', '34'), ('symbol', '*'), ('number', '2')]
```

Syntax tree:

```mermaid
flowchart TD
    A["op +"] --> B["num 12"]
    A --> C["op *"]
    C --> D["num 34"]
    C --> E["num 2"]
```

The evaluator works bottom-up: `34 * 2` is 68, then `12 + 68` is 80.

### Grammar

```
expression : term   (("+" | "-") term)*
term       : factor (("*" | "/") factor)*
factor     : NUMBER | "-" factor | "(" expression ")"
```

Each rule is one method in the parser. Rules lower down bind tighter, which is why `*` and `/` run before `+` and `-`.

## Requirements

- Python 3.8 or newer
- No extra packages

## Usage

1. Clone the repo:

   ```bash
   git clone https://github.com/filipphalas/Interpreter.git
   cd Interpreter
   ```

2. Start the prompt:

   ```bash
   python main.py
   ```

3. Type expressions. Type `exit` to quit.

   ```
   terp> 12 + 34 * 2
   80.0
   terp> (1 + 2) * 3
   9.0
   terp> -5 + 2
   -3.0
   terp> 5 / 0
   Error: Division by zero
   terp> exit
   ```

You can also use the stages from your own Python code:

```python
from tokenizer import tokenize
from parser import parse
from evaluator import evaluate

print(evaluate(parse(tokenize("12 + 34 * 2"))))
```

## Supported syntax

| Feature | Example |
|---------|---------|
| Whole numbers | `12`, `340` |
| Add, subtract | `1 + 2`, `5 - 3` |
| Multiply, divide | `4 * 3`, `8 / 2` |
| Precedence | `12 + 34 * 2` gives `80.0` |
| Left-to-right grouping | `10 - 3 - 2` gives `5.0` |
| Unary minus | `-5`, `-(2 + 3)` |
| Parentheses | `(1 + 2) * 3` |

Results are shown as decimals, so `6 / 2` prints `3.0`.

## Errors

The prompt prints a message and keeps running instead of crashing.

| Input | Message |
|-------|---------|
| `5 / 0` | `Error: Division by zero` |
| `5 +` | `Error: Unexpected end of input` |
| `(1 + 2` | `Error: Expected ')'` |
| `12 34` | `Error: Bad token` |

## Known limitations

- Decimal numbers like `3.14` are not supported yet.
- Variable names are not supported yet. The `=` symbol is tokenized but not parsed.
- A character the tokenizer doesn't know, such as a letter, may make it loop forever.

## Roadmap

```mermaid
flowchart LR
    A["Tokenizer"] --> B["Parser"] --> C["Evaluator"] --> D["REPL and errors"]
    D --> E["Variables<br/>x = 5"]
    E --> F["print and<br/>comparisons"]
    F --> G["if and while"]
    G --> H["Functions"]

    classDef done fill:#2da44e,stroke:#1a7f37,color:#ffffff
    classDef next fill:#bf8700,stroke:#9a6700,color:#ffffff
    classDef later fill:#6e7781,stroke:#57606a,color:#ffffff
    class A,B,C,D done
    class E next
    class F,G,H later
```

Green is done, amber is next, grey is later.

1. **Variables and assignment:** names in the tokenizer, `x = 5` in the parser, and an environment (a dictionary) in the evaluator.
2. **Better tokenizer:** decimal numbers and a clear error for unknown characters.
3. **`print` and comparisons:** `<`, `>`, `==`.
4. **Control flow:** `if` and `while`.
<<<<<<< HEAD
5. **Functions.**
=======
5. **Functions.**
>>>>>>> 3c75d9a2f1361b2405875fd90fc09557fe582416
