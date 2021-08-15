"""Tests for AlmostEqual Operator as added by the RealPython book."""

import unittest
from logging import getLogger
from ast import parse
from ast import AST


logger = getLogger(__name__)


class TestAlmostEqualOperator(unittest.TestCase):
    """Almost equal tests.

    Note:
        $ ./python -m unittest -v test.test_almost_equal.test_almost_equal.TestAlmostEqualOperator
        $ nodemon --exec "./python -m unittest -v --" --ext py,ini --watch Lib/test/test_almost_equal --watch Grammar/ test.test_almost_equal.test_almost_equal.TestAlmostEqualOperator
    """

    def test_almost_equal_operator_ast_node_is_created(self):
        """When the tokenizer and parser are properly integrated with the new AlmostEqual
        functionality, then an AlE AST node should be created in the process of
        parsing code with an `ALMOSTEQUAL` token like `~=`.
        """
        expression = f"1~=2"
        ast_: AST = parse(expression)
        self.assertIsInstance(ast_, AST)
        body = ast_.body[0]
        ale_ast_node: AST = body.value.ops[0]
        self.assertIsInstance(ale_ast_node, AST)
        self.assertTrue(f"ast.AlE" in str(ale_ast_node))
