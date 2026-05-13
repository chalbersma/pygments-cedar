import pytest
from pygments.token import Punctuation

from tests.conftest import lex


class TestPunctuation:
    @pytest.mark.parametrize("char", ["{", "}", "(", ")", "[", "]", ",", ";", "@"])
    def test_punctuation(self, lexer, char):
        tokens = lex(lexer, char)
        assert tokens == [(Punctuation, char)]
