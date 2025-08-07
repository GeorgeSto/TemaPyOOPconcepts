from app.services.compute import calculate_math
import pytest

def test_calculate_pow():
    result = calculate_math("pow", 2, 3)
    assert result == 8

def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate_math("invalid_op", 5)
