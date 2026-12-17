# Adieu, Adieu

A Python program that collects names until the user signals end-of-file (Ctrl+D), then bids farewell to everyone using natural English list formatting.

## Requirements

- Python 3
- `inflect` library

Install the dependency:

```bash
pip install inflect
```

## Run

```bash
python adieu.py
```

Enter one name per line. Press Ctrl+D (or Ctrl+Z followed by Enter on Windows) when finished.

The program uses `inflect` to join the names with the appropriate commas and conjunction.

## Example

```text
Name: Liesl
Name: Friedrich
Name:
Adieu, adieu, to Liesl and Friedrich
```
