# Figlet

A command-line program that converts input text into ASCII art using the `pyfiglet` library.

## Requirements

Install the dependency:

```bash
pip install pyfiglet
```

## Usage

Run with a randomly selected font:

```bash
python figlet.py
```

Run with a specific font:

```bash
python figlet.py -f slant
```

The long option is also supported:

```bash
python figlet.py --font slant
```

The program rejects invalid command-line arguments and font names with `Invalid usage`.

## Concepts practiced

- Importing and using a third-party library
- Creating objects from a class
- Retrieving and randomly selecting font names
- Reading command-line arguments with `sys.argv`
- Validating user input and handling invalid usage
- Rendering text as ASCII art
