import argparse
from pathlib import Path
from .key_manager import generate_key, load_key
from .encrypt import Encrypt


def main():
    parser = argparse.ArgumentParser(description="Simple folder encryptor using Fernet")
    sub = parser.add_subparsers(dest="cmd")

    gk = sub.add_parser("generate-key")
    gk.add_argument("--key-file", required=True)

    enc = sub.add_parser("encrypt-dir")
    enc.add_argument("--key-file", required=True)
    enc.add_argument("--target", required=True)

    dec = sub.add_parser("decrypt-dir")
    dec.add_argument("--key-file", required=True)
    dec.add_argument("--target", required=True)

    args = parser.parse_args()

    if args.cmd == "generate-key":
        generate_key(args.key_file)
        print(f"Key generated at {args.key_file}")
        return

    key = load_key(args.key_file)
    e = Encrypt(key)

    if args.cmd == "encrypt-dir":
        e.process_directory(Path(args.target), mode="encrypt")
        print("Encryption finished")
    elif args.cmd == "decrypt-dir":
        e.process_directory(Path(args.target), mode="decrypt")
        print("Decryption finished")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
