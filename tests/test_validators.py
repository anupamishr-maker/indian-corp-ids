import pytest
from indian_corp_ids import (
    gstin_checksum, is_valid_cin, is_valid_din, is_valid_gstin,
    is_valid_llpin, is_valid_pan, pan_holder_type,
)


def test_cin():
    assert is_valid_cin("L17110MH1973PLC019786")
    assert is_valid_cin(" u72200ka2001ptc028918 ")
    assert not is_valid_cin("L17110MH1973XYZ019786")  # bad ownership code
    assert not is_valid_cin("X17110MH1973PLC019786")  # bad listing flag
    assert not is_valid_cin("L17110MH1973PLC01978")   # too short


def test_din():
    assert is_valid_din("00012345")
    assert not is_valid_din("00000000")
    assert not is_valid_din("1234567")


def test_pan():
    assert is_valid_pan("ABCPE1234F")
    assert pan_holder_type("AAACR5055K") == "Company"
    assert not is_valid_pan("ABCXE1234F")  # X is not a holder type
    assert not is_valid_pan("ABCPE12345")


def test_llpin():
    assert is_valid_llpin("AAB-1234")
    assert not is_valid_llpin("AAB1234")


def test_gstin_roundtrip():
    base = "27AAACR5055K1Z"
    full = base + gstin_checksum(base)
    assert is_valid_gstin(full)
    wrong = "0" if full[-1] != "0" else "1"
    assert not is_valid_gstin(full[:-1] + wrong)


def test_gstin_rejects_bad_state_and_pan():
    assert not is_valid_gstin("00AAACR5055K1Z5")
    assert not is_valid_gstin("27AAAXR5055K1Z5")


def test_checksum_input():
    with pytest.raises(ValueError):
        gstin_checksum("SHORT")
