# resolve

Resolve hostnames to addresses and addresses back to hostnames. Asks the operating system's resolver, so the answer is exactly what every other program on this machine gets, including /etc/hosts. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install resolve
```

## Usage

```bash
resolve example.com            # A and AAAA records
resolve -4 example.com         # IPv4 only
resolve 8.8.8.8                # Reverse lookup (PTR)
resolve localhost github.com   # Several names at once
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-4                Only IPv4 addresses (A records)
-6                Only IPv6 addresses (AAAA records)
```

## Output

One line per answer: the name you asked for, the record type (A, AAAA or PTR) and the value. Exit code 0 when everything resolved, 1 when any lookup failed, 2 on bad options.

## Notes

- Uses the system resolver (getaddrinfo), not a raw DNS query.
- MX, TXT and other record types are out of scope by design.
- Born from pyng and purl: the lookup they both do first, on its own.

## Tests

```bash
python -m unittest discover -s test -v
```
