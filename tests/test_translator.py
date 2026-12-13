"""Тесты для транслятора."""
import pytest
from src.lexer import Lexer
from src.parser import Parser

def translate(text: str) -> dict:
    """Вспомогательная функция."""
    lexer = Lexer(text)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse()

def test_basic_number():
    assert translate("a is 1;") == {"a": 1}

def test_hex_number():
    assert translate("a is 0xFF;") == {"a": 255}

def test_array():
    assert translate("a is '( 1 2 3 );") == {"a": [1, 2, 3]}

def test_dict():
    assert translate("a is @{ x = 1; y = 2; };") == {"a": {"x": 1, "y": 2}}

def test_expression_math():
    assert translate("a is [+ 1 2];") == {"a": 3}
    assert translate("a is [* 2 3];") == {"a": 6}
    assert translate("a is [- 5 2];") == {"a": 3}

def test_expression_functions():
    assert translate("a is [mod 10 3];") == {"a": 1}
    assert translate("a is [len '( 1 2 3 )];") == {"a": 3}

def test_constant_usage():
    text = "a is 10; b is [+ a 5];"
    assert translate(text) == {"a": 10, "b": 15}

def test_syntax_error():
    with pytest.raises(SyntaxError):
        translate("a is ;")