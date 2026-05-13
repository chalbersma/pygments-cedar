from pygments.token import Name, Punctuation, String

from tests.conftest import lex


class TestEntityReferences:
    def test_namespace_type(self, lexer):
        tokens = lex(lexer, 'User::"alice"')
        assert tokens == [
            (Name.Namespace, "User"),
            (Punctuation, "::"),
            (String.Double, '"'),
            (String.Double, "alice"),
            (String.Double, '"'),
        ]

    def test_nested_namespace(self, lexer):
        tokens = lex(lexer, 'App::Folder::"shared"')
        assert tokens == [
            (Name.Namespace, "App"),
            (Punctuation, "::"),
            (Name.Namespace, "Folder"),
            (Punctuation, "::"),
            (String.Double, '"'),
            (String.Double, "shared"),
            (String.Double, '"'),
        ]
