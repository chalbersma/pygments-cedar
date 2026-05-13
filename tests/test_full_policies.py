from pygments.token import Keyword, Name, Operator, Punctuation, String

from tests.conftest import lex


class TestFullPolicies:
    def test_simple_permit(self, lexer):
        policy = "permit (principal, action, resource);"
        tokens = lex(lexer, policy)
        assert tokens[0] == (Keyword, "permit")
        assert (Keyword.Pseudo, "principal") in tokens
        assert (Keyword.Pseudo, "action") in tokens
        assert (Keyword.Pseudo, "resource") in tokens
        assert tokens[-1] == (Punctuation, ";")

    def test_policy_with_condition(self, lexer):
        policy = '''permit (principal, action, resource)
when { principal.role == "admin" };'''
        tokens = lex(lexer, policy)
        assert tokens[0] == (Keyword, "permit")
        assert (Keyword, "when") in tokens
        assert (Operator, "==") in tokens
        assert (String.Double, "admin") in tokens

    def test_policy_with_entity_constraint(self, lexer):
        policy = 'forbid (principal in Group::"banned", action, resource);'
        tokens = lex(lexer, policy)
        assert tokens[0] == (Keyword, "forbid")
        assert (Operator.Word, "in") in tokens
        assert (Name.Namespace, "Group") in tokens
        assert (String.Double, "banned") in tokens

    def test_policy_with_unless(self, lexer):
        policy = '''forbid (principal, action, resource)
unless { resource.public == true };'''
        tokens = lex(lexer, policy)
        assert tokens[0] == (Keyword, "forbid")
        assert (Keyword, "unless") in tokens
        assert (Keyword.Constant, "true") in tokens
