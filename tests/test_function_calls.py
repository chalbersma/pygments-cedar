from pygments.token import Name, Punctuation

from tests.conftest import lex


class TestFunctionCalls:
    def test_function_call(self, lexer):
        tokens = lex(lexer, "ip(")
        assert tokens == [
            (Name.Function, "ip"),
            (Punctuation, "("),
        ]

    def test_method_call(self, lexer):
        tokens = lex(lexer, "contains(")
        assert tokens == [
            (Name.Function, "contains"),
            (Punctuation, "("),
        ]
