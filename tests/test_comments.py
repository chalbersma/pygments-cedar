from pygments.token import Comment, Keyword, Whitespace

from tests.conftest import lex


class TestComments:
    def test_line_comment(self, lexer):
        tokens = lex(lexer, "// this is a comment")
        assert tokens == [(Comment.Single, "// this is a comment")]

    def test_comment_after_code(self, lexer):
        tokens = lex(lexer, "permit // allow")
        assert tokens == [
            (Keyword, "permit"),
            (Whitespace, " "),
            (Comment.Single, "// allow"),
        ]
