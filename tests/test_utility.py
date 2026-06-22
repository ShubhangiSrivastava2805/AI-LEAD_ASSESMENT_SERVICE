from app.utils.utility_functions import (
    generate_otp,
    validate_email,
    calculate_emi,
    mask_pan
)


def test_generate_otp():
    assert len(generate_otp()) == 6


def test_validate_email():
    assert validate_email("test@gmail.com") is True


def test_calculate_emi():
    assert calculate_emi(100000, 10, 5) > 0


def test_mask_pan():
    assert mask_pan("ABCDE1234F") == "ABXXXXX34F"