# generator.py
from nodes import (Type, Program, Stmt, VarDecl, Assign, 
                   WhileStmt, IfStmt, Literal, Variable, ArrayAccess, MaxOp, BinOp)
from environment import Environment
from typing import List

class LeetCodeRainWaterGenerator:
    def __init__(self):
        self.env = Environment()
        
    def generate_problem_solution(self, test_case: List[int]) -> Program:
        input_arr = "height"
        self.env.define(input_arr, Type.INT_ARRAY)
        self.env.define("n", Type.INT)
        
        statements = [
            VarDecl("left", Type.INT, Literal(0, Type.INT)),
            VarDecl("right", Type.INT, BinOp(Variable("n", Type.INT), "-", Literal(1, Type.INT), Type.INT)),
            VarDecl("left_max", Type.INT, Literal(0, Type.INT)),
            VarDecl("right_max", Type.INT, Literal(0, Type.INT)),
            VarDecl("water_trapped", Type.INT, Literal(0, Type.INT))
        ]
        
        for stmt in statements:
            if isinstance(stmt, VarDecl):
                self.env.define(stmt.name, stmt.var_type)
                
        loop_cond = BinOp(Variable("left", Type.INT), "<", Variable("right", Type.INT), Type.BOOL)
        
        self.env.enter_scope()
        if_cond = BinOp(
            ArrayAccess(input_arr, Variable("left", Type.INT), Type.INT),
            "<",
            ArrayAccess(input_arr, Variable("right", Type.INT), Type.INT),
            Type.BOOL
        )
        
        self.env.enter_scope()
        then_block = [
            Assign("left_max", MaxOp(Variable("left_max", Type.INT), ArrayAccess(input_arr, Variable("left", Type.INT), Type.INT), Type.INT)),
            Assign("water_trapped", BinOp(Variable("water_trapped", Type.INT), "+", BinOp(Variable("left_max", Type.INT), "-", ArrayAccess(input_arr, Variable("left", Type.INT), Type.INT), Type.INT), Type.INT)),
            Assign("left", BinOp(Variable("left", Type.INT), "+", Literal(1, Type.INT), Type.INT))
        ]
        self.env.exit_scope()
        
        self.env.enter_scope()
        else_block = [
            Assign("right_max", MaxOp(Variable("right_max", Type.INT), ArrayAccess(input_arr, Variable("right", Type.INT), Type.INT), Type.INT)),
            Assign("water_trapped", BinOp(Variable("water_trapped", Type.INT), "+", BinOp(Variable("right_max", Type.INT), "-", ArrayAccess(input_arr, Variable("right", Type.INT), Type.INT), Type.INT), Type.INT)),
            Assign("right", BinOp(Variable("right", Type.INT), "-", Literal(1, Type.INT), Type.INT))
        ]
        self.env.exit_scope()
        
        loop_body = [IfStmt(if_cond, then_block, else_block)]
        self.env.exit_scope()
        
        statements.append(WhileStmt(loop_cond, loop_body))
        
        return Program(statements, test_case)