import pytest
from pygments.token import Whitespace

from pygments_cedar.lexer import CedarLexer


@pytest.fixture
def lexer():
    return CedarLexer()


def lex(lexer, text):
    """Lex text and return list of (token_type, value) tuples, filtering trailing newline."""
    tokens = list(lexer.get_tokens(text))
    if tokens and tokens[-1] == (Whitespace, "\n"):
        tokens = tokens[:-1]
    return tokens
