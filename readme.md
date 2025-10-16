# Python File Encryption

This is a simple encryption cli made for study purposes

## Features

- Generate / load a Fernet key
- Encrypt all files inside a directory (recursive)
- Decrypt all `.enc` files back to originals
- Command-line interface (CLI)

## Quick start

1. Create a virtualenv and install dependency:

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install cryptography
```

2. Generate a key:

```bash
python -m src.cli generate-key --key-file secret.key
```

3. Encrypt a directory:

```bash
python -m src.cli encrypt-dir --key-file secret.key --target test_files
```

4. Decrypt a directory:

```bash
python -m src.cli decrypt-dir --key-file secret.key --target test_files
```
