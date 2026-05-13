from pygments.token import Keyword, Whitespace

from tests.conftest import lex


class TestKeywords:
    def test_permit(self, lexer):
        tokens = lex(lexer, "permit")
        assert tokens == [(Keyword, "permit")]

    def test_forbid(self, lexer):
        tokens = lex(lexer, "forbid")
        assert tokens == [(Keyword, "forbid")]

    def test_when(self, lexer):
        tokens = lex(lexer, "when")
        assert tokens == [(Keyword, "when")]

    def test_unless(self, lexer):
        tokens = lex(lexer, "unless")
        assert tokens == [(Keyword, "unless")]

    def test_if_then_else(self, lexer):
        tokens = lex(lexer, "if then else")
        assert tokens == [
            (Keyword, "if"),
            (Whitespace, " "),
            (Keyword, "then"),
            (Whitespace, " "),
            (Keyword, "else"),
        ]
