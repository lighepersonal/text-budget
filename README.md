# text-budget

Flag text lines longer than a configurable character limit.

Requires Python 3.11 or newer. Clone this repository and run the CLI from its root.

## Example

**`notes.txt`**

```text
short
	items
```

```sh
cd examples
python3 ../cli.py notes.txt --limit 8
```

```text
notes.txt:2: 9 > 8
```

Counts Unicode characters after expanding tabs. It does not estimate terminal cell widths for emoji or wide characters. Exit 1 means at least one line exceeded the limit.

## Tests

```sh
python3 -m unittest -v
```

MIT license.
