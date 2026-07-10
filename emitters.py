# emitters.py
from nodes import (ASTNode, Program, VarDecl, Assign, WhileStmt, 
                   IfStmt, Literal, Variable, ArrayAccess, MaxOp, BinOp, Type)

class CEmitter:
    def emit(self, node: ASTNode, indent: int = 0) -> str:
        spacing = "    " * indent
        if isinstance(node, Program):
            body = "\n".join(self.emit(st, indent + 1) for st in node.statements)
            arr_str = ", ".join(map(str, node.test_case))
            arr_len = len(node.test_case)
            return f"""#include <stdio.h>\n#include <stdbool.h>\n\nint trap(int* height, int n) {{
    if (n == 0) return 0;
{body}
    return water_trapped;
}}\n\nint main() {{
    int test_input[] = {{{arr_str}}};
    int result = trap(test_input, {arr_len});
    printf("Trapped Water (C Target Result): %d\\n", result);
    return 0;
}}"""
        elif isinstance(node, VarDecl):
            return f"{spacing}int {node.name} = {self.emit(node.init_expr)};"
        elif isinstance(node, Assign):
            return f"{spacing}{node.name} = {self.emit(node.expr)};"
        elif isinstance(node, WhileStmt):
            body = "\n".join(self.emit(st, indent + 1) for st in node.body)
            return f"{spacing}while ({self.emit(node.condition)}) {{\n{body}\n{spacing}}}"
        elif isinstance(node, IfStmt):
            then_b = "\n".join(self.emit(st, indent + 1) for st in node.then_branch)
            else_b = "\n".join(self.emit(st, indent + 1) for st in node.else_branch)
            return f"{spacing}if ({self.emit(node.condition)}) {{\n{then_b}\n{spacing}}} else {{\n{else_b}\n{spacing}}}"
        elif isinstance(node, ArrayAccess):
            return f"{node.array_name}[{self.emit(node.index_expr)}]"
        elif isinstance(node, MaxOp):
            l = self.emit(node.left)
            r = self.emit(node.right)
            return f"({l} > {r} ? {l} : {r})"
        elif isinstance(node, BinOp):
            return f"({self.emit(node.left)} {node.op} {self.emit(node.right)})"
        elif isinstance(node, Literal):
            return str(node.value)
        elif isinstance(node, Variable):
            return node.name

class PythonEmitter:
    def emit(self, node: ASTNode, indent: int = 0) -> str:
        spacing = "    " * indent
        if isinstance(node, Program):
            body = "\n".join(self.emit(st, indent + 2) for st in node.statements)
            arr_str = str(node.test_case)
            return f"""class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        if n == 0: return 0
{body}
        return water_trapped\n\nif __name__ == "__main__":
    sol = Solution()
    test_input = {arr_str}
    print(f"Trapped Water (Python Target Result): {{sol.trap(test_input)}}")"""
        elif isinstance(node, VarDecl) or isinstance(node, Assign):
            expr_n = node.init_expr if isinstance(node, VarDecl) else node.expr
            if isinstance(node, VarDecl) and node.name == "n": return ""
            return f"{spacing}{node.name} = {self.emit(expr_n)}"
        elif isinstance(node, WhileStmt):
            body = "\n".join(self.emit(st, indent + 1) for st in node.body)
            return f"{spacing}while {self.emit(node.condition)}:\n{body}"
        elif isinstance(node, IfStmt):
            then_b = "\n".join(self.emit(st, indent + 1) for st in node.then_branch)
            else_b = "\n".join(self.emit(st, indent + 1) for st in node.else_branch)
            return f"{spacing}if {self.emit(node.condition)}:\n{then_b}\n{spacing}else:\n{else_b}"
        elif isinstance(node, ArrayAccess):
            return f"{node.array_name}[{self.emit(node.index_expr)}]"
        elif isinstance(node, MaxOp):
            return f"max({self.emit(node.left)}, {self.emit(node.right)})"
        elif isinstance(node, BinOp):
            return f"({self.emit(node.left)} {node.op} {self.emit(node.right)})"
        elif isinstance(node, Literal):
            return str(node.value)
        elif isinstance(node, Variable):
            return node.name

class JavaEmitter:
    def emit(self, node: ASTNode, indent: int = 0) -> str:
        spacing = "    " * indent
        if isinstance(node, Program):
            body = "\n".join(self.emit(st, indent + 2) for st in node.statements)
            arr_str = ", ".join(map(str, node.test_case))
            return f"""public class Solution {{\n    public int trap(int[] height) {{\n        int n = height.length;\n        if (n == 0) return 0;\n{body}\n        return water_trapped;\n    }}\n\n    public static void main(String[] args) {{\n        Solution sol = new Solution();\n        int[] testInput = {{{arr_str}}};\n        System.out.println("Trapped Water (Java Target Result): " + sol.trap(testInput));\n    }}\n}}"""
        elif isinstance(node, VarDecl):
            if node.name == "n": return ""
            return f"{spacing}int {node.name} = {self.emit(node.init_expr)};"
        elif isinstance(node, Assign):
            return f"{spacing}{node.name} = {self.emit(node.expr)};"
        elif isinstance(node, WhileStmt):
            body = "\n".join(self.emit(st, indent + 1) for st in node.body)
            return f"{spacing}while ({self.emit(node.condition)}) {{\n{body}\n{spacing}}}"
        elif isinstance(node, IfStmt):
            then_b = "\n".join(self.emit(st, indent + 1) for st in node.then_branch)
            else_b = "\n".join(self.emit(st, indent + 1) for st in node.else_branch)
            return f"{spacing}if ({self.emit(node.condition)}) {{\n{then_b}\n{spacing}}} else {{\n{else_b}\n{spacing}}}"
        elif isinstance(node, ArrayAccess):
            return f"{node.array_name}[{self.emit(node.index_expr)}]"
        elif isinstance(node, MaxOp):
            return f"Math.max({self.emit(node.left)}, {self.emit(node.right)})"
        elif isinstance(node, BinOp):
            return f"({self.emit(node.left)} {node.op} {self.emit(node.right)})"
        elif isinstance(node, Literal):
            return str(node.value)
        elif isinstance(node, Variable):
            return node.name