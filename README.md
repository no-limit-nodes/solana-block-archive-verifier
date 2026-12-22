# Solana block archive verifier

Verify extracted block files against a trusted SHA-256 manifest using Python 3 and its standard library. The included two-block fixture is synthetic.

```sh
python3 verify.py fixture
```

Expected output: `Manifest: 2 blocks, slots 42–44`. Exit status 0 means all listed files matched. A missing file, invalid manifest, or checksum mismatch returns a nonzero status and a diagnostic.

For your own archive, pass its extracted directory. It must contain flat block_<slot>.json files and manifest.json with a files array. Each entry contains name and sha256 as shown in [the fixture](fixture/manifest.json). If your provider uses another layout, map its trusted manifest to this input format first.

The range is the smallest and largest listed slot. Gaps are allowed. The tool checks listed file contents only. It does not establish chain completeness, authenticate a manifest, or inspect unlisted files.

For available Solana slot ranges and delivery details, see [NoLimitNodes Historical Blocks](https://nolimitnodes.com/products/historical-blocks).
