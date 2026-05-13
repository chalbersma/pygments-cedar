from pygments.token import String

from tests.conftest import lex


class TestStrings:
    def test_simple_string(self, lexer):
        tokens = lex(lexer, '"hello"')
        assert tokens == [
            (String.Double, '"'),
            (String.Double, "hello"),
            (String.Double, '"'),
        ]

    def test_string_with_escape(self, lexer):
        tokens = lex(lexer, r'"say \"hi\""')
        assert tokens == [
            (String.Double, '"'),
            (String.Double, "say "),
            (String.Escape, '\\"'),
            (String.Double, "hi"),
            (String.Escape, '\\"'),
            (String.Double, '"'),
        ]

    def test_string_with_unicode_escape(self, lexer):
        tokens = lex(lexer, r'"caf\u{e9}"')
        assert tokens == [
            (String.Double, '"'),
            (String.Double, "caf"),
            (String.Escape, "\\u{e9}"),
            (String.Double, '"'),
        ]
