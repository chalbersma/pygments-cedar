from pathlib import Path

import pytest
from pygments.token import Error, Keyword, Name, Operator

from tests.conftest import lex

EXAMPLES_DIR = Path(__file__).parent / "examples"
EXAMPLE_FILES = sorted(EXAMPLES_DIR.glob("*.cedar"))


class TestExampleFiles:
    @pytest.mark.parametrize(
        "cedar_file",
        EXAMPLE_FILES,
        ids=[f.stem for f in EXAMPLE_FILES],
    )
    def test_no_error_tokens(self, lexer, cedar_file):
        """Ensure each example file lexes without any error tokens."""
        source = cedar_file.read_text()
        tokens = lex(lexer, source)
        error_tokens = [(tok, val) for tok, val in tokens if tok is Error]
        assert error_tokens == [], f"Unexpected error tokens in {cedar_file.name}: {error_tokens}"

    def test_ai_policy_has_expected_keywords(self, lexer):
        """Verify key structural elements in the AI policy file."""
        source = (EXAMPLES_DIR / "example_ai_policy.cedar").read_text()
        tokens = lex(lexer, source)
        token_values = {(tok, val) for tok, val in tokens}

        assert (Keyword, "permit") in token_values
        assert (Keyword, "forbid") in token_values
        assert (Keyword, "when") in token_values
        assert (Keyword.Pseudo, "principal") in token_values
        assert (Keyword.Pseudo, "action") in token_values
        assert (Keyword.Pseudo, "resource") in token_values
        assert (Keyword.Pseudo, "context") in token_values
        assert (Name.Namespace, "Action") in token_values
        assert (Operator, "==") in token_values
        assert (Operator, ">=") in token_values
        assert (Operator, "&&") in token_values
        assert (Operator, "||") in token_values
