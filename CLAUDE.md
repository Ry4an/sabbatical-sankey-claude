# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`tsv2sankey.py` converts a TSV file of financial flows into input for [SankeyMatic](https://sankeymatic.com/build/), a browser-based Sankey diagram builder.

## Usage

```bash
python tsv2sankey.py [--percent] < input.tsv
```

Input TSV columns (no header): `source`, `dollars`, `dest`, `percent`

- Default mode: uses the `dollars` column (strips leading `$`)
- `--percent` mode: uses the `percent` column (strips trailing `%`)

Output is pasted directly into SankeyMatic's input box. It consists of flow lines in `Source [amount] Destination` format followed by a hardcoded SankeyMatic settings block.

## Running

No dependencies beyond Python 3 stdlib. No build, lint, or test commands exist.
