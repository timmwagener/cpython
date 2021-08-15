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

    def test_exec_assertions(self):
        values = (
            (f"result=1.0>=2.0", False),
            (f"result=1.0<=1.01", True),
        )
        for expression, expected in values:
            with self.subTest(expression=expression, expected=expected):
                context = {}
                exec(expression, None, context)  # run
                self.assertIs(context["result"], expected)

    def test_almost_equal_operator_functional_for_float(self):
        """The almost equal operator `~=` should run a is_close functionality on the 2 operands
        and return a boolean result. The tolerance values are hardcoded.
        The almost equal operator is implemented as another variant of rich comparison
        internally.
        """
        values = (
            (f"result=1.0~=2.0", False),
            (f"result=1.0~=1.01", True),
            (f"result=1.0~=1.1", False),
            (f"result=1.0~=1.2", False),
            # provoke big relative tolerance
            (f"result=1000000000.0~=1000000000.5", True),
            # float richcompare is invoked, because the other
            # operand implements handling for the operator
            (f"result=1~=2.0", False),
            (f"result=1~=1.0", True),
            (f"result=1~=1.01", True),
            (f"result=1~=1.1", False),
            (f"result=1~=1.2", False),
            # only integers, long_richcompare is invoked
            (f"result=1~=1", True),
            (f"result=1~=2", False),
            (f"result=1~=0", False),
        )
        for expression, expected in values:
            with self.subTest(expression=expression, expected=expected):
                context = {}
                exec(expression, None, context)  # run
                self.assertIs(context["result"], expected)
