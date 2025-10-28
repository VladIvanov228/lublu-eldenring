import pytest
from EldenRing import infix_to_rpn, evaluate_rpn

def test_infix_to_rpn_basic():
    assert infix_to_rpn("3 + 4 * 2") == "3 4 2 * +"

def test_infix_to_rpn_parentheses():
    assert infix_to_rpn("10 + (2 * 3)") == "10 2 3 * +"

def test_infix_to_rpn_exponent():
    assert infix_to_rpn("2 ^ 3 ^ 2") == "2 3 2 ^ ^"

def test_infix_to_rpn_complex():
    expr = "3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3"
    expected_rpn = "3 4 2 * 1 5 - 2 3 ^ ^ / +"
    assert infix_to_rpn(expr) == expected_rpn

def test_evaluate_rpn_simple():
    assert evaluate_rpn("3 4 2 * +") == 11

def test_evaluate_rpn_complex():
    rpn_expr = "3 4 2 * 1 5 - 2 3 ^ ^ / +"
    result = evaluate_rpn(rpn_expr)
    assert abs(result - 3.0001220703125) < 1e-7

def test_mismatched_parentheses():
    with pytest.raises(ValueError):
        infix_to_rpn("3 + (4 * 2")

def test_invalid_token():
    with pytest.raises(ValueError):
        evaluate_rpn("3 4 & +")

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        evaluate_rpn("4 0 /")
