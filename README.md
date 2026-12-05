# indian-corp-ids

Lightweight, dependency-free Python validators for Indian corporate and tax identifiers.

| Identifier | Function | Example |
|---|---|---|
| CIN (Corporate Identification Number) | `is_valid_cin` | `L17110MH1973PLC019786` |
| DIN (Director Identification Number) | `is_valid_din` | `00012345` |
| PAN (Permanent Account Number) | `is_valid_pan`, `pan_holder_type` | `AAACR5055K` |
| GSTIN (incl. checksum) | `is_valid_gstin`, `gstin_checksum` | `27AAACR5055K1Z…` |
| LLPIN | `is_valid_llpin` | `AAB-1234` |

## Install

```bash
pip install git+https://github.com/anupamishr-maker/indian-corp-ids
```

## Use

```python
from indian_corp_ids import is_valid_cin, pan_holder_type, is_valid_gstin

is_valid_cin("L17110MH1973PLC019786")   # True
pan_holder_type("AAACR5055K")           # "Company"
```

## Scope

These functions check that an identifier is **well-formed** — structure, known codes, and
the GSTIN check digit. They do not confirm that the entity exists or is active; use the
MCA, Income Tax or GST portals for that.

## Contributing

Issues and pull requests are welcome — especially additional identifiers (TAN, Udyam,
IEC) and corrections to code lists.

## License

MIT
