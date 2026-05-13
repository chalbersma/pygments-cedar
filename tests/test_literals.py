from pygments.token import Keyword, Number

from tests.conftest import lex


class TestLiterals:
    def test_boolean_true(self, lexer):
        tokens = lex(lexer, "true")
        assert tokens == [(Keyword.Constant, "true")]

    def test_boolean_false(self, lexer):
        tokens = lex(lexer, "false")
        assert tokens == [(Keyword.Constant, "false")]

    def test_integer(self, lexer):
        tokens = lex(lexer, "42")
        assert tokens == [(Number.Integer, "42")]

    def test_negative_integer(self, lexer):
        tokens = lex(lexer, "-7")
        assert tokens == [(Number.Integer, "-7")]
