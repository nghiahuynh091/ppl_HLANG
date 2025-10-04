"""
Static Semantic Checker for HLang Programming Language
"""

from typing import Dict, List, Optional, Any
from ..utils.visitor import ASTVisitor
from ..utils.nodes import (
    ASTNode, Program, ConstDecl, FuncDecl, Param, VarDecl, Assignment, 
    IfStmt, WhileStmt, ForStmt, ReturnStmt, BreakStmt, ContinueStmt, 
    ExprStmt, BlockStmt, IntType, FloatType, BoolType, StringType, 
    VoidType, ArrayType, IdLValue, ArrayAccessLValue, BinaryOp, UnaryOp, 
    FunctionCall, ArrayAccess, Identifier, IntegerLiteral, FloatLiteral, 
    BooleanLiteral, StringLiteral, ArrayLiteral
)
from .static_error import (
    StaticError, Redeclared, Undeclared, TypeMismatchInExpression,
    TypeMismatchInStatement, TypeCannotBeInferred, NoEntryPoint,
    MustInLoop
)


class LocalUndeclaredIdentifier(Exception):
    def __init__(self, name):
        super().__init__(f"Undeclared Identifier: {name}")


class LocalUndeclaredFunction(Exception):
    def __init__(self, name):
        super().__init__(f"Undeclared Function: {name}")

class Symbol:
    """Represents a symbol in the symbol table"""
    def __init__(self, name: str, symbol_type: Any, kind: str, mutable: bool = True, value: Any = None):
        self.name = name
        self.type = symbol_type
        self.kind = kind  # 'Variable', 'Constant', 'Function', 'Parameter'
        self.mutable = mutable
        self.value = value

class SymbolTable:
    """Symbol table for managing scopes and declarations"""
    def __init__(self, parent=None):
        self.parent = parent
        self.symbols: Dict[str, Symbol] = {}
        
    def declare(self, symbol: Symbol):
        """Declare a symbol in current scope"""
        if symbol.name in self.symbols:
            raise Redeclared(symbol.kind, symbol.name)
        self.symbols[symbol.name] = symbol
        
    def lookup(self, name: str) -> Optional[Symbol]:
        """Look up a symbol in current scope and parent scopes"""
        if name in self.symbols:
            return self.symbols[name]
        if self.parent:
            return self.parent.lookup(name)
        return None
        
    def lookup_local(self, name: str) -> Optional[Symbol]:
        """Look up a symbol only in current scope"""
        return self.symbols.get(name)


class StaticChecker(ASTVisitor):
    """Static semantic analyzer for HLang programs"""
    
    NUMERIC_TYPES = {"int", "float"}
    BASIC_TYPES = {"int", "float", "bool", "string"}
    ARITHMETIC_OPS = {'+', '-', '*', '/', '%'}
    COMPARISON_OPS = {'<', '<=', '>', '>='}
    EQUALITY_OPS = {'==', '!='}
    LOGICAL_OPS = {'&&', '||'}
    
    def __init__(self):
        self.global_scope = SymbolTable()
        self.current_scope = self.global_scope
        self.current_function = None
        self.loop_depth = 0
        self.has_main_function = False
        self._declare_builtin_functions()
    
    def check_program(self, ast_node):
        """Main entry point for static checking"""
        return self.visit_program(ast_node)
    
    def _declare_builtin_functions(self):
        """Declare built-in functions in global scope"""
        builtins = [
            ("print", "(string) -> void"),
            ("input", "() -> string"),
            ("str", "(int|float|bool) -> string"),
            ("int", "(string) -> int"),
            ("float", "(string) -> float"),
            ("int2str", "(int) -> string"),
            ("float2str", "(float) -> string"),
            ("bool2str", "(bool) -> string"),
            ("str2int", "(string) -> int"),
            ("str2float", "(string) -> float"),
            ("len", "([T; N]) -> int")
        ]
        
        for name, signature in builtins:
            self.global_scope.symbols[name] = Symbol(name, signature, "Function", False)
    
    def _enter_scope(self):
        self.current_scope = SymbolTable(self.current_scope)
    
    def _exit_scope(self):
        if self.current_scope.parent:
            self.current_scope = self.current_scope.parent
    
    def _enter_loop(self):
        self.loop_depth += 1
    
    def _exit_loop(self):
        self.loop_depth -= 1
    
    def _type_to_string(self, type_node: Any) -> str:
        """Convert type node to string representation"""
        if isinstance(type_node, str):
            return type_node
        elif isinstance(type_node, IntType):
            return "int"
        elif isinstance(type_node, FloatType):
            return "float"
        elif isinstance(type_node, BoolType):
            return "bool"
        elif isinstance(type_node, StringType):
            return "string"
        elif isinstance(type_node, VoidType):
            return "void"
        elif isinstance(type_node, ArrayType):
            element_type = self._type_to_string(type_node.element_type)
            return f"[{element_type}; {type_node.size}]"
        else:
            return str(type_node)
    
    def _types_compatible(self, type1: str, type2: str) -> bool:
        return type1 == type2
    
    def _infer_type_from_expr(self, expr) -> str:
        if isinstance(expr, IntegerLiteral):
            return "int"
        elif isinstance(expr, FloatLiteral):
            return "float"
        elif isinstance(expr, BooleanLiteral):
            return "bool"
        elif isinstance(expr, StringLiteral):
            return "string"
        elif isinstance(expr, ArrayLiteral):
            if not expr.elements:
                return None
            element_type = self._infer_type_from_expr(expr.elements[0])
            if element_type is None:
                return None
            return f"[{element_type}; {len(expr.elements)}]"
        elif isinstance(expr, Identifier):
            symbol = self.current_scope.lookup(expr.name)
            if symbol:
                return symbol.type
            return None
        elif isinstance(expr, BinaryOp):
            return self._infer_binary_op_type(expr)
        elif isinstance(expr, UnaryOp):
            return self._infer_unary_op_type(expr)
        elif isinstance(expr, FunctionCall):
            return self._infer_function_call_type(expr)
        elif isinstance(expr, ArrayAccess):
            array_type = self._infer_type_from_expr(expr.array)
            if array_type and array_type.startswith('[') and ';' in array_type:
                element_type = self._extract_array_element_type(array_type)
                return element_type
            return None
        return None
    
    def _infer_binary_op_type(self, expr: BinaryOp) -> Optional[str]:
        left_type = self._infer_type_from_expr(expr.left)
        right_type = self._infer_type_from_expr(expr.right)
        
        if left_type is None or right_type is None:
            return None
            
        op = expr.operator
        
        if op in self.ARITHMETIC_OPS:
            if op == '+':
                if left_type == "string" and right_type in self.BASIC_TYPES:
                    return "string"
                elif left_type in {"int", "float", "bool"} and right_type == "string":
                    return "string"
            if op == '%' and (left_type != "int" or right_type != "int"):
                return None
            if left_type in self.NUMERIC_TYPES and right_type in self.NUMERIC_TYPES:
                return "float" if "float" in [left_type, right_type] else "int"
            return None
            
        elif op in self.COMPARISON_OPS:
            if left_type in self.NUMERIC_TYPES and right_type in self.NUMERIC_TYPES:
                return "bool"
            return None
            
        elif op in self.EQUALITY_OPS:
            if left_type == right_type:
                return "bool"
            elif ((left_type == "int" and right_type == "float") or 
                  (left_type == "float" and right_type == "int")):
                return "bool"
            return None
            
        elif op in self.LOGICAL_OPS:
            if left_type == "bool" and right_type == "bool":
                return "bool"
            return None
            
        elif op == '>>':
            if isinstance(expr.right, Identifier):
                symbol = self.current_scope.lookup(expr.right.name)
                if symbol and symbol.kind == "Function":
                    func_type = symbol.type
                    if " -> " in func_type:
                        return func_type.split(" -> ")[1]
                return None
            else:
                return self._infer_type_from_expr(expr.right)
            
        return None
    
    def _infer_unary_op_type(self, expr: UnaryOp) -> Optional[str]:
        operand_type = self._infer_type_from_expr(expr.operand)
        
        if operand_type is None:
            return None
            
        op = expr.operator
        
        if op in ['+', '-']:
            if operand_type in self.NUMERIC_TYPES:
                return operand_type
        elif op == '!':
            if operand_type == "bool":
                return "bool"
                
        return None
    
    def _infer_function_call_type(self, expr: FunctionCall) -> Optional[str]:
        if isinstance(expr.function, Identifier):
            symbol = self.current_scope.lookup(expr.function.name)
            if symbol and symbol.kind == "Function":
                func_type = symbol.type
                if " -> " in func_type:
                    return func_type.split(" -> ")[1]
        return None
    
    def visit_program(self, node: Program, o=None):
        for const_decl in node.const_decls:
            const_decl.accept(self, o)
            
        for func_decl in node.func_decls:
            if func_decl.name == "main":
                return_type_str = self._type_to_string(func_decl.return_type)
                if len(func_decl.params) == 0 and return_type_str == "void":
                    self.has_main_function = True
            
            func_type = self._build_function_type(func_decl)
            func_symbol = Symbol(func_decl.name, func_type, "Function", False)
            try:
                self.current_scope.declare(func_symbol)
            except Redeclared:
                raise Redeclared("Function", func_decl.name)
        
        for func_decl in node.func_decls:
            func_decl.accept(self, o)
            
        if not self.has_main_function:
            raise NoEntryPoint()
    
    def visit_const_decl(self, node: ConstDecl, o=None):
        node.value.accept(self, o)
        
        if node.type_annotation:
            declared_type = self._type_to_string(node.type_annotation)
            inferred_type = self._infer_type_from_expr(node.value)
            
            if inferred_type is None and hasattr(node.value, 'elements') and len(node.value.elements) == 0:
                if declared_type.startswith('[') and '; 0]' in declared_type:
                    const_type = declared_type
                else:
                    raise TypeCannotBeInferred(node)
            elif inferred_type is None:
                raise TypeCannotBeInferred(node)
            elif not self._types_compatible(declared_type, inferred_type):
                raise TypeMismatchInStatement(node)
            else:
                const_type = declared_type
        else:
            const_type = self._infer_type_from_expr(node.value)
            if const_type is None:
                raise TypeCannotBeInferred(node)
        
        const_symbol = Symbol(node.name, const_type, "Constant", False, node.value)
        self.current_scope.declare(const_symbol)
    
    def visit_func_decl(self, node: FuncDecl, o=None):
        self._enter_scope()
        self.current_function = node
        
        for param in node.params:
            param_type = self._type_to_string(param.param_type)
            param_symbol = Symbol(param.name, param_type, "Parameter", False)
            try:
                self.current_scope.declare(param_symbol)
            except Redeclared:
                raise Redeclared("Parameter", param.name)
        
        return_type = self._type_to_string(node.return_type)
        self._check_function_body(node.body, return_type)
        
        self.current_function = None
        self._exit_scope()
    
    def visit_var_decl(self, node: VarDecl, o=None):
        node.value.accept(self, o)
        
        if node.type_annotation:
            declared_type = self._type_to_string(node.type_annotation)
            inferred_type = self._infer_type_from_expr(node.value)
            
            if inferred_type is None and hasattr(node.value, 'elements') and len(node.value.elements) == 0:
                if declared_type.startswith('[') and '; 0]' in declared_type:
                    var_type = declared_type
                else:
                    raise TypeMismatchInStatement(node)
            elif inferred_type is None:
                raise TypeCannotBeInferred(node)
            elif not self._types_compatible(declared_type, inferred_type):
                raise TypeMismatchInStatement(node)
            else:
                var_type = declared_type
        else:
            var_type = self._infer_type_from_expr(node.value)
            if var_type is None:
                raise TypeCannotBeInferred(node)
            if var_type == "void":
                raise TypeMismatchInStatement(node)
        
        var_symbol = Symbol(node.name, var_type, "Variable", True, node.value)
        self.current_scope.declare(var_symbol)
    
    def visit_assignment(self, node: Assignment, o=None):
        node.value.accept(self, o)
        
        if isinstance(node.lvalue, IdLValue):
            symbol = self.current_scope.lookup(node.lvalue.name)
            if symbol is None:
                raise LocalUndeclaredIdentifier(node.lvalue.name)
            
            if symbol.kind not in ["Variable", "Constant", "Parameter"]:
                raise LocalUndeclaredIdentifier(node.lvalue.name)
            
            if not symbol.mutable:
                raise TypeMismatchInStatement(node)
            
            lvalue_type = symbol.type
        elif isinstance(node.lvalue, ArrayAccessLValue):
            node.lvalue.accept(self, o)
            
            root_identifier = self._get_root_identifier(node.lvalue.array)
            if root_identifier:
                array_symbol = self.current_scope.lookup(root_identifier.name)
                if array_symbol and not array_symbol.mutable:
                    raise TypeMismatchInStatement(node)
            
            array_type = self._infer_type_from_expr(node.lvalue.array)
            index_type = self._infer_type_from_expr(node.lvalue.index)
            
            if index_type != "int":
                raise TypeMismatchInStatement(node)
            
            if array_type and array_type.startswith('[') and ';' in array_type:
                lvalue_type = self._extract_array_element_type(array_type)
            else:
                raise TypeMismatchInStatement(node)
        else:
            raise TypeMismatchInStatement(node)
        
        rvalue_type = self._infer_type_from_expr(node.value)
        if rvalue_type is None or not self._types_compatible(lvalue_type, rvalue_type):
            raise TypeMismatchInStatement(node)
    
    def visit_if_stmt(self, node: IfStmt, o=None):
        node.condition.accept(self, o)
        condition_type = self._infer_type_from_expr(node.condition)
        if condition_type != "bool":
            raise TypeMismatchInStatement(node)
        
        node.then_stmt.accept(self, o)
        
        for elif_condition, elif_stmt in node.elif_branches:
            elif_condition.accept(self, o)
            elif_condition_type = self._infer_type_from_expr(elif_condition)
            if elif_condition_type != "bool":
                raise TypeMismatchInStatement(node)
            elif_stmt.accept(self, o)
        
        if node.else_stmt:
            node.else_stmt.accept(self, o)
    
    def visit_while_stmt(self, node: WhileStmt, o=None):
        node.condition.accept(self, o)
        condition_type = self._infer_type_from_expr(node.condition)
        if condition_type != "bool":
            raise TypeMismatchInStatement(node)
        
        self._enter_loop()
        node.body.accept(self, o)
        self._exit_loop()
    
    def visit_for_stmt(self, node: ForStmt, o=None):
        node.iterable.accept(self, o)
        iterable_type = self._infer_type_from_expr(node.iterable)
        
        if not (iterable_type and iterable_type.startswith('[') and ';' in iterable_type):
            raise TypeMismatchInStatement(node)
        
        element_type = self._extract_array_element_type(iterable_type)
        
        self._enter_scope()
        loop_var_symbol = Symbol(node.variable, element_type, "Variable", True)
        self.current_scope.declare(loop_var_symbol)
        
        self._enter_loop()
        if hasattr(node.body, 'statements'):
            for stmt in node.body.statements:
                stmt.accept(self, o)
        else:
            node.body.accept(self, o)
        self._exit_loop()
        
        self._exit_scope()
    
    def visit_return_stmt(self, node: ReturnStmt, o=None):
        if self.current_function is None:
            return
        
        expected_return_type = self._type_to_string(self.current_function.return_type)
        
        if node.value is None:
            if expected_return_type != "void":
                raise TypeMismatchInStatement(node)
        else:
            node.value.accept(self, o)
            actual_return_type = self._infer_type_from_expr(node.value)
            
            if expected_return_type == "void":
                raise TypeMismatchInStatement(node)
            
            if actual_return_type is None or not self._types_compatible(expected_return_type, actual_return_type):
                raise TypeMismatchInStatement(node)
    
    def visit_break_stmt(self, node: BreakStmt, o=None):
        if self.loop_depth == 0:
            raise MustInLoop(node)
    
    def visit_continue_stmt(self, node: ContinueStmt, o=None):
        if self.loop_depth == 0:
            raise MustInLoop(node)
    
    def visit_expr_stmt(self, node: ExprStmt, o=None):
        try:
            node.expr.accept(self, o)
            
            if isinstance(node.expr, FunctionCall):
                if isinstance(node.expr.function, Identifier):
                    symbol = self.current_scope.lookup(node.expr.function.name)
                    if symbol and symbol.kind == "Function":
                        func_type = symbol.type
                        if " -> " in func_type:
                            return_type = func_type.split(" -> ")[1]
                            if return_type != "void":
                                raise TypeMismatchInStatement(node)
            elif isinstance(node.expr, BinaryOp) and node.expr.operator == '>>':
                node.expr.accept(self, o)
                result_type = self._infer_binary_op_type(node.expr)
                if result_type and result_type != "void":
                    raise TypeMismatchInStatement(node)
                                
        except TypeMismatchInExpression as e:
            if isinstance(node.expr, FunctionCall):
                raise TypeMismatchInStatement(node)
            elif isinstance(node.expr, BinaryOp) and node.expr.operator == '>>':
                raise TypeMismatchInStatement(node)
            else:
                raise
    
    def visit_block_stmt(self, node: BlockStmt, o=None):
        self._enter_scope()
        for stmt in node.statements:
            stmt.accept(self, o)
        self._exit_scope()
    
    def visit_binary_op(self, node: BinaryOp, o=None):
        op = node.operator
        
        if op == '>>':
            node.left.accept(self, o)
            left_type = self._infer_type_from_expr(node.left)
            
            if isinstance(node.right, FunctionCall):
                if not isinstance(node.right.function, Identifier):
                    node.right.accept(self, o)
                    raise TypeMismatchInExpression(node)
                
                func_name = node.right.function.name
                symbol = self.current_scope.lookup(func_name)
                if symbol is None or symbol.kind != "Function":
                    raise LocalUndeclaredFunction(func_name)
                
                func_type = symbol.type
                if " -> " not in func_type:
                    raise TypeMismatchInExpression(node)
                
                param_part, return_part = func_type.split(" -> ")
                param_part = param_part.strip()
                return_part = return_part.strip()
                
                if param_part == "()":
                    expected_param_types = []
                else:
                    param_part = param_part[1:-1]
                    expected_param_types = [t.strip() for t in param_part.split(',')]

                if return_part == "void":
                    raise TypeMismatchInExpression(node)

                provided_args = [node.left] + node.right.args

                if len(provided_args) != len(expected_param_types):
                    raise TypeMismatchInExpression(node)

                for arg in node.right.args:
                    arg.accept(self, o)

                if not all(self._infer_type_from_expr(provided_arg) == expected_type 
                          and self._infer_type_from_expr(provided_arg) is not None
                          for provided_arg, expected_type in zip(provided_args, expected_param_types)):
                    raise TypeMismatchInExpression(node)
            elif isinstance(node.right, Identifier):
                symbol = self.current_scope.lookup(node.right.name)
                if symbol is None or symbol.kind != "Function":
                    raise LocalUndeclaredFunction(node.right.name)
                
                func_type = symbol.type
                if " -> " in func_type:
                    param_part, return_part = func_type.split(" -> ")
                    param_part = param_part.strip()
                    return_part = return_part.strip()
                    
                    if param_part == "()":
                        raise TypeMismatchInExpression(node)
                    else:
                        param_part = param_part[1:-1]
                        param_types = [t.strip() for t in param_part.split(',')]
                        first_param_type = param_types[0]
                        
                        if symbol.name == "str":
                            if left_type not in ["int", "float", "bool"]:
                                raise TypeMismatchInExpression(node)
                        elif symbol.name in ["int", "float"]:
                            if left_type != "string":
                                raise TypeMismatchInExpression(node)
                        else:
                            if left_type != first_param_type:
                                raise TypeMismatchInExpression(node)
                    
                    if return_part == "void":
                        raise TypeMismatchInExpression(node)
                
            else:
                node.right.accept(self, o)
                raise TypeMismatchInExpression(node)
            return
        
        node.left.accept(self, o)
        node.right.accept(self, o)
        
        left_type = self._infer_type_from_expr(node.left)
        right_type = self._infer_type_from_expr(node.right)
        
        if left_type is None or right_type is None:
            raise TypeMismatchInExpression(node)
        
        if op in ['+', '-', '*', '/', '%']:
            if op == '+':
                if left_type == "string" and right_type in ["string", "int", "float", "bool"]:
                    return
                elif left_type in ["int", "float", "bool"] and right_type == "string":
                    return
                elif left_type in ["int", "float"] and right_type in ["int", "float"]:
                    return
                else:
                    raise TypeMismatchInExpression(node)
            elif op == '%':
                if left_type != "int" or right_type != "int":
                    raise TypeMismatchInExpression(node)
            else:
                if not (left_type in ["int", "float"] and right_type in ["int", "float"]):
                    raise TypeMismatchInExpression(node)
                    
        elif op in ['<', '<=', '>', '>=']:
            if not (left_type in ["int", "float"] and right_type in ["int", "float"]):
                raise TypeMismatchInExpression(node)
                
        elif op in ['==', '!=']:
            if left_type != right_type:
                if not ((left_type == "int" and right_type == "float") or 
                       (left_type == "float" and right_type == "int")):
                    raise TypeMismatchInExpression(node)
                
        elif op in ['&&', '||']:
            if left_type != "bool" or right_type != "bool":
                raise TypeMismatchInExpression(node)
                
        else:
            raise TypeMismatchInExpression(node)
    
    def visit_unary_op(self, node: UnaryOp, o=None):
        node.operand.accept(self, o)
        
        operand_type = self._infer_type_from_expr(node.operand)
        if operand_type is None:
            raise TypeMismatchInExpression(node)
        
        op = node.operator
        
        if op in ['+', '-']:
            if operand_type not in ["int", "float"]:
                raise TypeMismatchInExpression(node)
        elif op == '!':
            if operand_type != "bool":
                raise TypeMismatchInExpression(node)
        else:
            raise TypeMismatchInExpression(node)
    
    def visit_function_call(self, node: FunctionCall, o=None):
        for arg in node.args:
            arg.accept(self, o)
        
        if isinstance(node.function, Identifier):
            symbol = self.current_scope.lookup(node.function.name)
            if symbol is None or symbol.kind != "Function":
                raise LocalUndeclaredFunction(node.function.name)
            
            self._check_function_call_signature(node, symbol)
        else:
            raise TypeMismatchInExpression(node)
    
    def visit_array_access(self, node: ArrayAccess, o=None):
        node.array.accept(self, o)
        node.index.accept(self, o)
        
        array_type = self._infer_type_from_expr(node.array)
        index_type = self._infer_type_from_expr(node.index)
        
        if index_type != "int":
            raise TypeMismatchInExpression(node)
        
        if not (array_type and array_type.startswith('[') and ';' in array_type):
            raise TypeMismatchInExpression(node)
    
    def visit_array_literal(self, node: ArrayLiteral, o=None):
        if not node.elements:
            return
        
        for element in node.elements:
            element.accept(self, o)
        
        first_type = self._infer_type_from_expr(node.elements[0])
        if first_type is None:
            raise TypeMismatchInExpression(node)
        
        if not all(self._infer_type_from_expr(element) == first_type 
                   for element in node.elements[1:]):
            raise TypeMismatchInExpression(node)
    
    def visit_identifier(self, node: Identifier, o=None):
        symbol = self.current_scope.lookup(node.name)
        if symbol is None:
            raise LocalUndeclaredIdentifier(node.name)
        if symbol.kind == "Function":
            raise LocalUndeclaredIdentifier(node.name)
    
    def visit_integer_literal(self, node: IntegerLiteral, o=None):
        pass
    
    def visit_float_literal(self, node: FloatLiteral, o=None):
        pass
    
    def visit_boolean_literal(self, node: BooleanLiteral, o=None):
        pass
    
    def visit_string_literal(self, node: StringLiteral, o=None):
        pass
    
    def visit_id_lvalue(self, node: IdLValue, o=None):
        symbol = self.current_scope.lookup(node.name)
        if symbol is None:
            raise LocalUndeclaredIdentifier(node.name)
    
    def visit_array_access_lvalue(self, node: ArrayAccessLValue, o=None):
        node.array.accept(self, o)
        node.index.accept(self, o)
        
        array_type = self._infer_type_from_expr(node.array)
        index_type = self._infer_type_from_expr(node.index)
        
        if index_type != "int":
            raise TypeMismatchInExpression(node)
        
        if not (array_type and array_type.startswith('[') and ';' in array_type):
            raise TypeMismatchInExpression(node)
    
    def visit_int_type(self, node: IntType, o=None):
        return "int"
    
    def visit_float_type(self, node: FloatType, o=None):
        return "float"
    
    def visit_bool_type(self, node: BoolType, o=None):
        return "bool"
    
    def visit_string_type(self, node: StringType, o=None):
        return "string"
    
    def visit_void_type(self, node: VoidType, o=None):
        return "void"
    
    def visit_array_type(self, node: ArrayType, o=None):
        element_type = node.element_type.accept(self, o)
        return f"[{element_type}; {node.size}]"
    
    def visit_param(self, node: Param, o=None):
        return node.param_type.accept(self, o)
    
    def _get_root_identifier(self, expr):
        if isinstance(expr, Identifier):
            return expr
        elif isinstance(expr, ArrayAccess):
            return self._get_root_identifier(expr.array)
        else:
            return None
    
    def _extract_array_element_type(self, array_type: str) -> str:
        if not array_type or not array_type.startswith('['):
            return None
        
        bracket_count = 0
        i = 1
        
        while i < len(array_type):
            if array_type[i] == '[':
                bracket_count += 1
            elif array_type[i] == ']':
                bracket_count -= 1
            elif array_type[i] == ';' and bracket_count == 0:
                return array_type[1:i].strip()
            i += 1
        
        return None
    
    def _build_function_type(self, func_decl: FuncDecl) -> str:
        param_types = [self._type_to_string(param.param_type) for param in func_decl.params]
        return_type = self._type_to_string(func_decl.return_type)
        
        params_str = ', '.join(param_types) if param_types else ''
        return f"({params_str}) -> {return_type}"
    
    def _check_function_call_signature(self, call_node: FunctionCall, func_symbol: Symbol):
        func_type = func_symbol.type
        
        if " -> " not in func_type:
            raise TypeMismatchInExpression(call_node)
        
        param_part, return_part = func_type.split(" -> ")
        
        if func_symbol.name in ["str", "int", "float", "int2str", "float2str", "bool2str", "str2int", "str2float"]:
            if len(call_node.args) != 1:
                raise TypeMismatchInExpression(call_node)
            
            if func_symbol.name in ["int2str"]:
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type != "int":
                    raise TypeMismatchInExpression(call_node)
            elif func_symbol.name in ["float2str"]:
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type != "float":
                    raise TypeMismatchInExpression(call_node)
            elif func_symbol.name in ["bool2str"]:
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type != "bool":
                    raise TypeMismatchInExpression(call_node)
            elif func_symbol.name in ["str2int", "str2float"]:
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type != "string":
                    raise TypeMismatchInExpression(call_node)
            elif func_symbol.name == "str":
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type not in ["int", "float", "bool"]:
                    raise TypeMismatchInExpression(call_node)
            elif func_symbol.name in ["int", "float"]:
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type != "string":
                    raise TypeMismatchInExpression(call_node)
            return
        elif func_symbol.name == "len":
            if len(call_node.args) != 1:
                raise TypeMismatchInExpression(call_node)
            arg_type = self._infer_type_from_expr(call_node.args[0])
            if not (arg_type and arg_type.startswith('[') and ';' in arg_type):
                raise TypeMismatchInExpression(call_node)
            return
        elif func_symbol.name in ["print", "input"]:
            expected_param_count = 1 if func_symbol.name == "print" else 0
            if len(call_node.args) != expected_param_count:
                raise TypeMismatchInExpression(call_node)
            if func_symbol.name == "print":
                arg_type = self._infer_type_from_expr(call_node.args[0])
                if arg_type != "string":
                    raise TypeMismatchInExpression(call_node)
            return
        
        param_part = param_part.strip()
        if param_part == "()":
            expected_param_types = []
        else:
            param_part = param_part[1:-1]
            expected_param_types = [t.strip() for t in param_part.split(',')]
        
        if len(call_node.args) != len(expected_param_types):
            raise TypeMismatchInExpression(call_node)
        
        if not all(self._types_compatible(expected_type, self._infer_type_from_expr(arg)) 
                   and self._infer_type_from_expr(arg) is not None
                   for arg, expected_type in zip(call_node.args, expected_param_types)):
            raise TypeMismatchInExpression(call_node)
    
    def _check_function_body(self, statements: List, expected_return_type: str):
        for stmt in statements:
            stmt.accept(self, None)
        
        if expected_return_type != "void":
            if not self._has_return_on_all_paths(statements):
                raise TypeMismatchInStatement(self.current_function)
    
    def _has_return_on_all_paths(self, statements: List) -> bool:
        for stmt in statements:
            if isinstance(stmt, ReturnStmt):
                return True
            elif isinstance(stmt, IfStmt):
                if stmt.else_stmt is not None:
                    then_has_return = self._statement_has_return(stmt.then_stmt)
                    else_has_return = self._statement_has_return(stmt.else_stmt)
                    if then_has_return and else_has_return:
                        return True
            elif isinstance(stmt, BlockStmt):
                if self._has_return_on_all_paths(stmt.statements):
                    return True
        return False
    
    def _statement_has_return(self, stmt) -> bool:
        if isinstance(stmt, ReturnStmt):
            return True
        elif isinstance(stmt, BlockStmt):
            return self._has_return_on_all_paths(stmt.statements)
        elif isinstance(stmt, IfStmt):
            if stmt.else_stmt is not None:
                return self._statement_has_return(stmt.then_stmt) and self._statement_has_return(stmt.else_stmt)
        return False