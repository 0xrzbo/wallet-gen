from __future__ import annotations

import argparse
import os
import sys

from bip_utils import (
    Bip39SeedGenerator,
    Bip44,
    Bip44Coins,
    Bip44Changes,
)


def read_mnemonic(path: str | None) -> str:
    if path:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()

    return sys.stdin.read().strip()


def generate_wallets(mnemonic: str, count: int):
    seed = Bip39SeedGenerator(mnemonic).Generate()

    account = (
        Bip44.FromSeed(seed, Bip44Coins.ETHEREUM)
        .Purpose()
        .Coin()
        .Account(0)
        .Change(Bip44Changes.CHAIN_EXT)
    )

    for index in range(count):
        node = account.AddressIndex(index)

        yield {
            "index": index,
            "address": node.PublicKey().ToAddress(),
            "private_key": node.PrivateKey().Raw().ToHex(),
        }


def write_keys_to_file(path: str, wallets) -> None:
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print(f"Error: {path} already exists. Refusing to overwrite.", file=sys.stderr)
        sys.exit(1)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        for w in wallets:
            f.write(f"{w['index']:4d}  {w['private_key']}\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "mnemonic_file",
        nargs="?",
        help="File containing mnemonic phrase. Reads stdin if omitted.",
    )
    parser.add_argument(
        "-n",
        "--count",
        type=int,
        default=10,
        help="Number of addresses to generate.",
    )
    parser.add_argument(
        "--show-keys",
        action="store_true",
        help="Also print private keys to stdout.",
    )
    parser.add_argument(
        "--output-keys",
        metavar="FILE",
        help="Write private keys to a file (mode 0600).",
    )

    args = parser.parse_args()

    if args.show_keys and args.output_keys:
        parser.error("--show-keys and --output-keys are mutually exclusive")

    if args.output_keys and os.path.exists(args.output_keys):
        print(
            f"Error: {args.output_keys} already exists. Refusing to overwrite.",
            file=sys.stderr,
        )
        sys.exit(1)

    mnemonic = read_mnemonic(args.mnemonic_file)

    wallets = list(generate_wallets(mnemonic, args.count))

    for w in wallets:
        if args.show_keys:
            print(
                f"{w['index']:4d}  "
                f"{w['address']}  "
                f"{w['private_key']}"
            )
            if w["index"] == 0:
                print(
                    "WARNING: Private keys are being printed to stdout.",
                    file=sys.stderr,
                )
        else:
            print(f"{w['index']:4d}  {w['address']}")

    if args.output_keys:
        write_keys_to_file(args.output_keys, wallets)
        print(
            f"Private keys written to {args.output_keys} (mode 0600)",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
