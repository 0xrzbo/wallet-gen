# Ethereum Wallet Generator

Generate Ethereum addresses and private keys from a BIP-39 mnemonic phrase.

## How to Use

Generate 10 addresses from a mnemonic file:

```bash
uv run main.py mnemonic.txt
```

Generate 50 addresses:

```bash
uv run main.py mnemonic.txt -n 50
```

Read mnemonic from standard input:

```bash
echo "your mnemonic phrase here" | uv run main.py -n 10
```

Example output:

```text
0  0x9858EfFD232B4033E47d90003D41EC34EcaEda94  1ab42cc412b618bd...
1  0x6Fac4D18c912343BF86fa7049364Dd4E424Ab9C0  9a983cb3d832fbde...
```

## Security

Anyone with access to the mnemonic phrase or generated private keys can control the associated funds. Keep them secret.
