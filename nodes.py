# nodes.py
from typing import List, Union

class Type:
    INT = "INT"
    INT_ARRAY = "INT_ARRAY"
    BOOL = "BOOL"

class ASTNode:
    pass

class Expr(ASTNode):
    def __init__(self, eval_type: str):
        self.eval_type = eval_type

class Literal(Expr):
    def __init__(self, value: Union[int, bool], eval_type: str):
        super().__init__(eval_type)
        self.value = value

class Variable(Expr):
    def __init__(self, name: str, eval_type: str):
        super().__init__(eval_type)
        self.name = name

class ArrayAccess(Expr):
    def __init__(self, array_name: str, index_expr: Expr, eval_type: str):
        super().__init__(eval_type)
        self.array_name = array_name
        self.index_expr = index_expr

class MaxOp(Expr):
    def __init__(self, left: Expr, right: Expr, eval_type: str):
        super().__init__(eval_type)
        self.left = left
        self.right = right

class BinOp(Expr):
    def __init__(self, left: Expr, op: str, right: Expr, eval_type: str):
        super().__init__(eval_type)
        self.left = left
        self.op = op
        self.right = right

class Stmt(ASTNode):
    pass

class VarDecl(Stmt):
    def __init__(self, name: str, var_type: str, init_expr: Expr):
        self.name = name
        self.var_type = var_type
        self.init_expr = init_expr

class Assign(Stmt):
    def __init__(self, name: str, expr: Expr):
        self.name = name
        self.expr = expr

class WhileStmt(Stmt):
    def __init__(self, condition: Expr, body: List[Stmt]):
        self.condition = condition
        self.body = body

class IfStmt(Stmt):
    def __init__(self, condition: Expr, then_branch: List[Stmt], else_branch: List[Stmt]):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch

class Program(ASTNode):
    def __init__(self, statements: List[Stmt], test_case: List[int]):
        self.statements = statements
        self.test_case = test_case