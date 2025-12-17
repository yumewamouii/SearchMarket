import pytest

from searchmarket.services.log_sequence_validator import LogSequenceValidator


def test_log_sequence_validator_happy_path():
    lines = [
        "2024-01-01 | INFO | user-service | host | issued",
        "   ",
        "2024-01-01 | INFO | publisher | host | send",
        "2024-01-01 | INFO | subscriber | host | recv",
    ]
    validator = LogSequenceValidator(("user-service", "publisher", "subscriber"))
    assert validator.validate(lines)


def test_log_sequence_validator_detects_issue():
    lines = [
        "2024-01-01 | INFO | publisher | host | send",
        "2024-01-01 | INFO | user-service | host | issued",
    ]
    validator = LogSequenceValidator(("user-service", "publisher"))
    assert not validator.validate(lines)


def test_log_sequence_validator_accepts_empty():
    validator = LogSequenceValidator(())
    assert validator.validate(["anything"])


def test_log_sequence_validator_invalid_line():
    validator = LogSequenceValidator(("app",))
    with pytest.raises(ValueError):
        validator.validate(["broken line"])
