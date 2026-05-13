from pygments.token import Keyword

from tests.conftest import lex


class TestScopeKeywords:
    def test_principal(self, lexer):
        tokens = lex(lexer, "principal")
        assert tokens == [(Keyword.Pseudo, "principal")]

    def test_action(self, lexer):
        tokens = lex(lexer, "action")
        assert tokens == [(Keyword.Pseudo, "action")]

    def test_resource(self, lexer):
        tokens = lex(lexer, "resource")
        assert tokens == [(Keyword.Pseudo, "resource")]

    def test_context(self, lexer):
        tokens = lex(lexer, "context")
        assert tokens == [(Keyword.Pseudo, "context")]
