# Bank Account Project

A small bank account implementation that uses `@property` to validate the balance.

## Project structure

```
bank_project/
├── bank/
│   ├── __init__.py      # public exports of the package
│   ├── account.py       # BankAccount class (core logic)
│   ├── exceptions.py    # custom exceptions (all are ValueError)
│   ├── console.py       # input/output layer
│   └── cli.py           # interactive menu
├── tests/
│   ├── test_account.py  # unit tests for the account logic
│   └── test_cli.py      # menu tests with fake input
├── main.py              # run the interactive program
├── demo.py              # the test code from the assignment
└── README.md
```

## Architecture

- **Domain** (`account.py`, `exceptions.py`): banking rules only; no `input` or `print`.
- **I/O** (`console.py`): `input` and `print` are injected so the menu is testable.
- **UI** (`cli.py`): the menu; depends on the domain, never the other way around.
- **Entry point** (`main.py`): wires everything together.

## Error handling

- Negative balance, zero/negative amounts, and over-withdrawal raise `ValueError` (via custom exceptions).
- Non-numeric input, `nan`, and `inf` are rejected both in the console and in the class itself.
- An empty owner name is asked again in the menu.
- `Ctrl+C` and `Ctrl+D` close the program cleanly without a traceback.

## Usage

```bash
python main.py                 # interactive menu
python demo.py                 # the assignment's test code
python -m unittest -v          # run all tests
```

Requires Python 3.8+; no external dependencies.
