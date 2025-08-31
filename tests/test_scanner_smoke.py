from app.firmware_checker import parse_version, is_outdated

def test_parse_version():
    assert parse_version("fw v1.2.3 build") == "1.2.3"
    assert parse_version("no version") is None

def test_is_outdated():
    assert is_outdated("1.2.3", "1.2.4") is True
    assert is_outdated("2.0.0", "1.9.9") is False
