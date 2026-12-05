"""Format validators for Indian corporate and tax identifiers.

These checks confirm an identifier is *well-formed*. They do not confirm it
exists or is active — use the MCA, Income Tax or GST portals for that.
"""
from __future__ import annotations

import re

__all__ = [
    "is_valid_cin",
    "is_valid_din",
    "is_valid_pan",
    "is_valid_gstin",
    "is_valid_llpin",
    "gstin_checksum",
    "pan_holder_type",
]
__version__ = "0.1.0"

# CIN: listing status + NIC code + state + year + ownership + registration no.
CIN_OWNERSHIP = {
    "PLC", "PTC", "GOI", "SGC", "FLC", "FTC", "GAP", "GAT", "NPL", "ULL", "ULT", "OPC",
}
_CIN_RE = re.compile(r"^([LU])(\d{5})([A-Z]{2})(\d{4})([A-Z]{3})(\d{6})$")

PAN_HOLDER_TYPES = {
    "P": "Individual",
    "C": "Company",
    "H": "Hindu Undivided Family",
    "F": "Firm / LLP",
    "A": "Association of Persons",
    "T": "Trust",
    "B": "Body of Individuals",
    "L": "Local Authority",
    "J": "Artificial Juridical Person",
    "G": "Government",
}
_PAN_RE = re.compile(r"^[A-Z]{3}([A-Z])[A-Z]\d{4}[A-Z]$")
_DIN_RE = re.compile(r"^\d{8}$")
_LLPIN_RE = re.compile(r"^[A-Z]{3}-\d{4}$")
_GSTIN_RE = re.compile(r"^(\d{2})([A-Z]{5}\d{4}[A-Z])([1-9A-Z])Z([0-9A-Z])$")
_B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _clean(value: str) -> str:
    return value.strip().upper() if isinstance(value, str) else ""


def is_valid_cin(cin: str) -> bool:
    """Corporate Identification Number, e.g. ``L17110MH1973PLC019786``."""
    m = _CIN_RE.match(_clean(cin))
    if not m:
        return False
    year = int(m.group(4))
    return 1850 <= year <= 2100 and m.group(5) in CIN_OWNERSHIP


def is_valid_din(din: str) -> bool:
    """Director Identification Number: 8 digits, not all zeros."""
    d = _clean(din)
    return bool(_DIN_RE.match(d)) and d != "00000000"


def pan_holder_type(pan: str) -> str | None:
    """Return the holder category encoded in the PAN's 4th character."""
    m = _PAN_RE.match(_clean(pan))
    return PAN_HOLDER_TYPES.get(m.group(1)) if m else None


def is_valid_pan(pan: str) -> bool:
    """Permanent Account Number, e.g. ``ABCPE1234F``."""
    return pan_holder_type(pan) is not None


def is_valid_llpin(llpin: str) -> bool:
    """LLP Identification Number, e.g. ``AAB-1234``."""
    return bool(_LLPIN_RE.match(_clean(llpin)))


def gstin_checksum(first14: str) -> str:
    """Compute the GSTIN check character for the first 14 characters."""
    s = _clean(first14)
    if len(s) != 14 or any(c not in _B36 for c in s):
        raise ValueError("expected 14 alphanumeric characters")
    total = 0
    for i, ch in enumerate(s):
        product = _B36.index(ch) * (1 if i % 2 == 0 else 2)
        total += product // 36 + product % 36
    return _B36[(36 - total % 36) % 36]


def is_valid_gstin(gstin: str) -> bool:
    """GST Identification Number, including state code, embedded PAN and checksum."""
    g = _clean(gstin)
    m = _GSTIN_RE.match(g)
    if not m:
        return False
    state = int(m.group(1))
    if not (1 <= state <= 38 or state == 97 or state == 99):
        return False
    if not is_valid_pan(m.group(2)):
        return False
    return gstin_checksum(g[:14]) == g[14]
