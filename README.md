# wallet-gen

Derive Ethereum addresses and private keys from a BIP-39 mnemonic phrase using BIP-44 derivation path `m/44'/60'/0'/0/`.

## Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

## Installation

```bash
uv sync
```

Or install globally:

```bash
uv pip install .
```

## Usage

After installation, use the `wallet-gen` command (or `uv run wallet-gen`):

### Generate 10 addresses from a mnemonic file (default)

```bash
uv run wallet-gen mnemonic.txt
```

### Generate a custom number of addresses

```bash
uv run wallet-gen mnemonic.txt -n 50
```

### Read mnemonic from standard input

```bash
echo "your twelve word mnemonic phrase here" | uv run wallet-gen -n 10
```

### Show private keys on stdout

```bash
uv run wallet-gen mnemonic.txt --show-keys
```

### Write private keys to a file (mode 0600)

```bash
uv run wallet-gen mnemonic.txt --output-keys keys.txt
```

## Output

By default, only indices and addresses are printed:

```text
   0  0x9858EfFD232B4033E47d90003D41EC34EcaEda94
   1  0x6Fac4D18c912343BF86fa7049364Dd4E424Ab9C0
   2  0xb766...
```

With `--show-keys`, private keys are also included:

```text
   0  0x9858EfFD232B4033E47d90003D41EC34EcaEda94  1ab42cc412b618bd...
   1  0x6Fac4D18c912343BF86fa7049364Dd4E424Ab9C0  9a983cb3d832fbde...
```

## CLI Options

| Option | Description |
| --- | --- |
| `mnemonic_file` | Path to file containing mnemonic phrase (optional, reads stdin if omitted) |
| `-n`, `--count` | Number of addresses to generate (default: 10) |
| `--show-keys` | Print private keys to stdout |
| `--output-keys FILE` | Write private keys to a file with restrictive permissions (0600) |

Note: `--show-keys` and `--output-keys` are mutually exclusive.

## Dependencies

- [bip-utils](https://github.com/ebellocchia/bip_utils) — BIP-39 mnemonic and BIP-44 key derivation

## Security

- Private keys written to files use mode `0600` (owner read/write only).
- Never share your mnemonic phrase or generated private keys.
- Anyone with access to them can control the associated funds.
- Consider using an air-gapped machine for wallet generation.
