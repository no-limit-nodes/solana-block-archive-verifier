<h1 align="center">Solana Block Archive Verifier</h1>

<p align="center">
  <b>Find missing block files and checksum mismatches before starting a backfill.</b><br>
  <sub>Run one Python command against an extracted archive and its trusted manifest. Try the included two-block synthetic fixture with the Python standard library. From <a href="https://nolimitnodes.com/products/historical-blocks">NoLimitNodes</a>.</sub>
</p>

<p align="center">
  <a href="#quickstart"><img alt="Python 3" src="https://img.shields.io/badge/language-Python_3-3776AB?style=flat-square"></a>
  <a href="#manifest-format"><img alt="SHA-256" src="https://img.shields.io/badge/checksum-SHA--256-green?style=flat-square"></a>
  <a href="https://nolimitnodes.com/products/historical-blocks"><img alt="Powered by NoLimitNodes" src="https://img.shields.io/badge/powered%20by-NoLimitNodes-FBDE00?style=flat-square&amp;labelColor=000000"></a>
  <a href="https://solana.com"><img alt="Solana" src="https://img.shields.io/badge/chain-Solana-9945FF?style=flat-square"></a>
</p>

<p align="center"><a href="#quickstart">Quickstart</a> · <a href="#manifest-format">Manifest format</a> · <a href="#coverage">Coverage</a></p>

---

## Quickstart

```sh
python3 verify.py fixture
```

Expected output: `Manifest: 2 blocks, slots 42–44`. Exit status 0 means all listed files matched. A missing file, invalid manifest, or checksum mismatch returns a nonzero status and a diagnostic.

## Manifest format

For your own archive, pass its extracted directory. It must contain flat block_<slot>.json files and manifest.json with a files array. Each entry contains name and sha256 as shown in [the fixture](fixture/manifest.json). If your provider uses another layout, map its trusted manifest to this input format first.

## Coverage

The range is the smallest and largest listed slot. Gaps are allowed. The tool checks listed file contents only. It does not establish chain completeness, authenticate a manifest, or inspect unlisted files.

For available Solana slot ranges and delivery details, see [NoLimitNodes Historical Blocks](https://nolimitnodes.com/products/historical-blocks).

## Related repositories

More open-source tools from NoLimitNodes:

- [pumpfun-historical-data](https://github.com/no-limit-nodes/pumpfun-historical-data): Pump.fun historical data sample with DuckDB backtesting recipes
- [hyperliquid-historical-data](https://github.com/no-limit-nodes/hyperliquid-historical-data): Hyperliquid historical data sample with DuckDB backtesting recipes
- [nolimitnodes-solana-data-examples](https://github.com/no-limit-nodes/nolimitnodes-solana-data-examples): DuckDB and Python examples for Solana swap and block datasets

See [all NoLimitNodes repositories](https://github.com/no-limit-nodes).
