from __future__ import annotations

import argparse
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

    args = parser.parse_args()

    mnemonic = read_mnemonic(args.mnemonic_file)

    for wallet in generate_wallets(mnemonic, args.count):
        print(
            f"{wallet['index']:4d}  "
            f"{wallet['address']}  "
            f"{wallet['private_key']}"
        )


if __name__ == "__main__":
    main()
