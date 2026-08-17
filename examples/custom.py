from typing import TYPE_CHECKING

from astroid import nodes

from pylint.checkers import BaseChecker

if TYPE_CHECKING:
    from pylint.lint import PyLinter



class MyAstroidChecker(BaseChecker):

    name = "custom"
    msgs = {
        "W0001": ("Message that will be emitted", "message-symbol", "Message help")
    }
    options = (
        (
            "store-locals-indicator",
            {
                "default": "properties",
                "help": (
                    "The expression name that indicates that the locals should "
                    "be stored"
                ),
            },
        ),
    )

    def visit_call(self, node: nodes.Call) -> None:
        if not (
            isinstance(node.func, nodes.Attribute)
            and isinstance(node.func.expr, nodes.Name)
            and node.func.expr.name == self.config.store_locals_indicator
            and node.func.attrname == "create"
        ):
            return
        in_class = node.frame(future=True)
        for param in node.args:
            in_class.locals[param.name] = node


def register(linter: "PyLinter") -> None:
    linter.register_checker(MyAstroidChecker(linter))
