import pytest
from pygments.token import Operator

from tests.conftest import lex


class TestOperators:
    @pytest.mark.parametrize("op", ["in", "has", "like", "is"])
    def test_word_operators(self, lexer, op):
        tokens = lex(lexer, op)
        assert tokens == [(Operator.Word, op)]

    @pytest.mark.parametrize("op", ["==", "!=", "<", ">", "<=", ">="])
    def test_comparison_operators(self, lexer, op):
        tokens = lex(lexer, op)
        assert tokens == [(Operator, op)]

    @pytest.mark.parametrize("op", ["&&", "||", "!"])
    def test_logical_operators(self, lexer, op):
        tokens = lex(lexer, op)
        assert tokens == [(Operator, op)]

    @pytest.mark.parametrize("op", ["+", "-", "*"])
    def test_arithmetic_operators(self, lexer, op):
        tokens = lex(lexer, op)
        assert tokens == [(Operator, op)]
