from pygments.lexer import RegexLexer, bygroups, words, include
from pygments.token import (
    Comment,
    Keyword,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Text,
    Whitespace,
)


class CedarLexer(RegexLexer):
    """Pygments lexer for the Cedar policy language."""

    name = "Cedar"
    aliases = ["cedar"]
    filenames = ["*.cedar"]
    mimetypes = ["text/x-cedar"]

    tokens = {
        "root": [
            # Whitespace
            (r"\s+", Whitespace),
            # Line comments
            (r"//.*$", Comment.Single),
            # Policy effect keywords
            (words(("permit", "forbid"), suffix=r"\b"), Keyword),
            # Scope keywords
            (words(("principal", "action", "resource", "context"), suffix=r"\b"), Keyword.Pseudo),
            # Condition keywords
            (words(("when", "unless"), suffix=r"\b"), Keyword),
            # Operators
            (words(("in", "has", "like", "is"), suffix=r"\b"), Operator.Word),
            (words(("if", "then", "else"), suffix=r"\b"), Keyword),
            # Boolean and special literals
            (words(("true", "false"), suffix=r"\b"), Keyword.Constant),
            # Comparison and arithmetic operators
            (r"[<>!=]=", Operator),
            (r"[<>]", Operator),
            # Logical operators
            (r"&&|\|\||!", Operator),
            (r"[+*]", Operator),
            (r"\.", Operator),
            # Numbers (negative integers)
            (r"-\d+", Number.Integer),
            (r"\d+", Number.Integer),
            # Minus as operator (after numbers, so -7 is caught first)
            (r"-", Operator),
            # Strings
            (r'"', String.Double, "string"),
            # Entity type path and literal (e.g., Namespace::Type::"id")
            (r"([A-Z_]\w*)(::)", bygroups(Name.Namespace, Punctuation)),
            # Function/method calls
            (r"([a-zA-Z_]\w*)(\()", bygroups(Name.Function, Punctuation)),
            # Identifiers
            (r"[a-zA-Z_]\w*", Name),
            # Punctuation
            (r"[{}()\[\],;@]", Punctuation),
        ],
        "string": [
            (r'\\[\\"\*nrt0]', String.Escape),
            (r'\\u\{[0-9a-fA-F]+\}', String.Escape),
            (r'[^"\\]+', String.Double),
            (r'"', String.Double, "#pop"),
        ],
    }
