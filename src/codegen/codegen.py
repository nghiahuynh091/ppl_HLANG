"""
Code Generator for HLang programming language.
This module implements a code generator that traverses AST nodes and generates
Java bytecode using the Emitter and Frame classes.
"""

from ast import Sub
from typing import Any, List, Optional
from ..utils.visitor import ASTVisitor
from ..utils.nodes import *
from .emitter import Emitter
from .frame import Frame
from .error import IllegalOperandException, IllegalRuntimeException
from .io import IO_SYMBOL_LIST
from .utils import *
from functools import *


class CodeGenerator(ASTVisitor):
    def __init__(self):
        self.class_name = "HLang"
        self.emit = Emitter(self.class_name + ".j")

    def get_array_descriptor(self, array_type):
        """Generate JVM array type descriptor for a given ArrayType."""
        if not isinstance(array_type, ArrayType):
            return "[I"  # fallback
            
        element_type = array_type.element_type
        if isinstance(element_type, IntType):
            return "[I"
        elif isinstance(element_type, FloatType):
            return "[F"
        elif isinstance(element_type, BoolType):
            return "[Z"
        elif isinstance(element_type, StringType):
            return "[Ljava/lang/String;"
        elif isinstance(element_type, ArrayType):
            inner_descriptor = self.emit.get_jvm_type(element_type)
            return "[" + inner_descriptor
        else:
            return "[I"  # fallback

    def emit_array_clone(self, array_type, frame=None):
        """Emit array cloning instructions with proper type checking."""
        array_descriptor = self.get_array_descriptor(array_type)
        self.emit.print_out(f"invokevirtual {array_descriptor}/clone()Ljava/lang/Object;\n")
        self.emit.print_out(f"checkcast {array_descriptor}\n")
        if frame:
            frame.push()
            frame.pop()

    def emit_array_creation(self, element_type, frame):
        """Emit array creation instructions based on element type."""
        if type(element_type) is IntType:
            return self.emit.emit_new_array("int")
        elif type(element_type) is FloatType:
            return self.emit.emit_new_array("float")
        elif type(element_type) is StringType:
            frame.push()
            return "anewarray java/lang/String\n"
        elif type(element_type) is BoolType:
            return self.emit.emit_new_array("boolean")
        elif type(element_type) is ArrayType:
            frame.push()
            array_descriptor = self.get_array_descriptor(element_type)
            return f"anewarray {array_descriptor}\n"
        else:
            frame.push()
            return "anewarray [Ljava/lang/Object;\n"

    def convert_type_to_ast(self, typ):
        """Convert string type representation to AST type object."""
        if isinstance(typ, str):
            if typ == 'int':
                return IntType()
            elif typ == 'float':
                return FloatType()
            elif typ == 'bool':
                return BoolType()
            elif typ == 'string':
                return StringType()
            elif typ == 'void':
                return VoidType()
            else:
                return typ
        else:
            return typ

    def visit_program(self, node: "Program", o: Any = None):
        self.emit.print_out(self.emit.emit_prolog(self.class_name, "java/lang/Object"))

        global_env = SubBody(None, IO_SYMBOL_LIST)

        # Generate field declarations for global constants
        for const_decl in node.const_decls:
            if hasattr(const_decl, 'value'):
                if hasattr(const_decl.value, '__class__') and const_decl.value.__class__.__name__ == 'ArrayLiteral':
                    if const_decl.value.elements:
                        first_elem = const_decl.value.elements[0]
                        if hasattr(first_elem, 'value'):
                            if isinstance(first_elem.value, int):
                                const_type = ArrayType(IntType(), len(const_decl.value.elements))
                            elif isinstance(first_elem.value, float):
                                const_type = ArrayType(FloatType(), len(const_decl.value.elements))
                            else:
                                const_type = ArrayType(IntType(), len(const_decl.value.elements))
                        else:
                            const_type = ArrayType(IntType(), len(const_decl.value.elements))
                    else:
                        const_type = ArrayType(IntType(), 0)
                else:
                    if hasattr(const_decl.value, '__class__'):
                        if const_decl.value.__class__.__name__ == 'StringLiteral':
                            const_type = StringType()
                        elif const_decl.value.__class__.__name__ == 'BooleanLiteral':
                            const_type = BoolType()
                        elif const_decl.value.__class__.__name__ == 'FloatLiteral':
                            const_type = FloatType()
                        elif const_decl.value.__class__.__name__ == 'IntegerLiteral':
                            const_type = IntType()
                        else:
                            const_type = const_decl.value_type if hasattr(const_decl, 'value_type') else IntType()
                    else:
                        const_type = const_decl.value_type if hasattr(const_decl, 'value_type') else IntType()
            else:
                const_type = const_decl.value_type if hasattr(const_decl, 'value_type') else IntType()
                
            field_decl = self.emit.emit_attribute(const_decl.name, const_type, True, None)
            self.emit.print_out(field_decl)

        for const_decl in node.const_decls:
            if hasattr(const_decl, 'value'):
                if hasattr(const_decl.value, '__class__') and const_decl.value.__class__.__name__ == 'ArrayLiteral':
                    if const_decl.value.elements:
                        first_elem = const_decl.value.elements[0]
                        if hasattr(first_elem, 'value'):
                            if isinstance(first_elem.value, int):
                                const_type = ArrayType(IntType(), len(const_decl.value.elements))
                            elif isinstance(first_elem.value, float):
                                const_type = ArrayType(FloatType(), len(const_decl.value.elements))
                            else:
                                const_type = ArrayType(IntType(), len(const_decl.value.elements))
                        else:
                            const_type = ArrayType(IntType(), len(const_decl.value.elements))
                    else:
                        const_type = ArrayType(IntType(), 0)
                else:
                    if hasattr(const_decl.value, '__class__'):
                        if const_decl.value.__class__.__name__ == 'StringLiteral':
                            const_type = StringType()
                        elif const_decl.value.__class__.__name__ == 'BooleanLiteral':
                            const_type = BoolType()
                        elif const_decl.value.__class__.__name__ == 'FloatLiteral':
                            const_type = FloatType()
                        elif const_decl.value.__class__.__name__ == 'IntegerLiteral':
                            const_type = IntType()
                        else:
                            const_type = const_decl.value_type if hasattr(const_decl, 'value_type') else IntType()
                    else:
                        const_type = const_decl.value_type if hasattr(const_decl, 'value_type') else IntType()
            else:
                const_type = const_decl.value_type if hasattr(const_decl, 'value_type') else IntType()

            const_symbol = Symbol(const_decl.name, const_type, const_decl.value)
            const_symbol.is_global = True
            global_env = SubBody(None, [const_symbol] + global_env.sym)

        for func_decl in node.func_decls:
            param_types = list(map(lambda x: x.param_type, func_decl.params))
            func_symbol = Symbol(
                func_decl.name,
                FunctionType(param_types, func_decl.return_type),
                CName(self.class_name),
            )
            global_env = SubBody(None, [func_symbol] + global_env.sym)

        if node.const_decls:
            self.emit.print_out(self.emit.emit_method("<clinit>", FunctionType([], VoidType()), True))
            clinit_frame = Frame("<clinit>", VoidType())
            for const_decl in node.const_decls:
                if hasattr(const_decl, 'value'):
                    value_code, value_type = self.visit(const_decl.value, Access(clinit_frame, global_env.sym))
                    self.emit.print_out(value_code)
                    self.emit.print_out(self.emit.emit_put_static(f"HLang/{const_decl.name}", value_type, clinit_frame))
            self.emit.print_out(self.emit.emit_return(VoidType(), clinit_frame))
            self.emit.print_out(self.emit.emit_end_method(clinit_frame))

        for func_decl in node.func_decls:
            frame = Frame(func_decl.name, func_decl.return_type)
            self.generate_method(func_decl, SubBody(frame, global_env.sym))

        self.generate_method(
            FuncDecl("<init>", [], VoidType(), []),
            SubBody(Frame("<init>", VoidType()), []),
        )
        self.emit.emit_epilog()

    def generate_method(self, node: "FuncDecl", o: SubBody = None):
        frame = o.frame

        is_init = node.name == "<init>"
        is_main = node.name == "main"

        param_types = list(map(lambda x: x.param_type, node.params))
        if is_main:
            param_types = [ArrayType(StringType(), 0)]
        return_type = node.return_type

        self.emit.print_out(
            self.emit.emit_method(
                node.name, FunctionType(param_types, return_type), not is_init
            )
        )

        frame.enter_scope(True)

        from_label = frame.get_start_label()
        to_label = frame.get_end_label()

        if is_init:
            this_idx = frame.get_new_index()

            self.emit.print_out(
                self.emit.emit_var(
                    this_idx, "this", ClassType(self.class_name), from_label, to_label
                )
            )
        elif is_main:
            args_idx = frame.get_new_index()
            self.emit.print_out(
                self.emit.emit_var(
                    args_idx, "args", ArrayType(StringType(), 0), from_label, to_label
                )
            )
        else:
            o = reduce(lambda acc, cur: self.visit(cur, acc), node.params, o)

        self.emit.print_out(self.emit.emit_label(from_label, frame))

        if is_init:
            self.emit.print_out(
                self.emit.emit_read_var(
                    "this", ClassType(self.class_name), this_idx, frame
                )
            )
            self.emit.print_out(self.emit.emit_invoke_special(frame))

        o = reduce(lambda acc, cur: self.visit(cur, acc), node.body, o)

        if type(return_type) is VoidType or return_type == "void":
            self.emit.print_out(self.emit.emit_return(VoidType(), frame))

        self.emit.print_out(self.emit.emit_label(to_label, frame))

        self.emit.print_out(self.emit.emit_end_method(frame))

        frame.exit_scope()

    def visit_const_decl(self, node: "ConstDecl", o: Any = None):
        const_symbol = Symbol(
            node.name,
            node.value_type if hasattr(node, 'value_type') else IntType(),
            node.value
        )
        return SubBody(None, [const_symbol] + (o.sym if o and hasattr(o, 'sym') else []))

    def visit_func_decl(self, node: "FuncDecl", o: SubBody = None):
        frame = Frame(node.name, node.return_type)
        self.generate_method(node, SubBody(frame, o.sym))
        param_types = list(map(lambda x: x.param_type, node.params))
        return SubBody(
            None,
            [
                Symbol(
                    node.name,
                    FunctionType(param_types, node.return_type),
                    CName(self.class_name),
                )
            ]
            + o.sym,
        )

    def visit_param(self, node: "Param", o: Any = None):
        idx = o.frame.get_new_index()
        self.emit.print_out(
            self.emit.emit_var(
                idx,
                node.name,
                node.param_type,
                o.frame.get_start_label(),
                o.frame.get_end_label(),
            )
        )

        return SubBody(
            o.frame,
            [Symbol(node.name, node.param_type, Index(idx))] + o.sym,
        )


    def visit_int_type(self, node: "IntType", o: Any = None):
        pass

    def visit_float_type(self, node: "FloatType", o: Any = None):
        pass

    def visit_bool_type(self, node: "BoolType", o: Any = None):
        pass

    def visit_string_type(self, node: "StringType", o: Any = None):
        pass

    def visit_void_type(self, node: "VoidType", o: Any = None):
        pass

    def visit_array_type(self, node: "ArrayType", o: Any = None):
        pass


    def visit_var_decl(self, node: "VarDecl", o: SubBody = None):
        idx = o.frame.get_new_index()

        if node.type_annotation is not None:
            type_annotation = self.convert_type_to_ast(node.type_annotation)
        elif node.value is not None:
            _, inferred_type = self.visit(node.value, Access(o.frame, o.sym))
            type_annotation = self.convert_type_to_ast(inferred_type)
        else:
            type_annotation = self.convert_type_to_ast('void')

        self.emit.print_out(
            self.emit.emit_var(
                idx,
                node.name,
                type_annotation,
                o.frame.get_start_label(),
                o.frame.get_end_label(),
            )
        )

        new_sym = Symbol(node.name, type_annotation, Index(idx))
        new_env = SubBody(o.frame, [new_sym] + o.sym)

        if node.value is not None:
            value_c, value_t = self.visit(node.value, Access(new_env.frame, new_env.sym))
            self.emit.print_out(value_c)
            if isinstance(value_t, ArrayType):
                if isinstance(node.value, Identifier):
                    self.emit_array_clone(value_t, new_env.frame)
                elif hasattr(node.value, '__class__') and node.value.__class__.__name__ == 'ArrayAccess':
                    self.emit_array_clone(value_t, new_env.frame)
            
            self.emit.print_out(self.emit.emit_write_var(node.name, type_annotation, idx, o.frame))

        return new_env

    def visit_assignment(self, node: "Assignment", o: SubBody = None):
        if hasattr(node.lvalue, 'array'):
            array_c, array_t = self.visit(node.lvalue.array, Access(o.frame, o.sym))
            index_c, index_t = self.visit(node.lvalue.index, Access(o.frame, o.sym))
            value_c, value_t = self.visit(node.value, Access(o.frame, o.sym))

            self.emit.print_out(array_c)
            self.emit.print_out(index_c)
            self.emit.print_out(value_c)
            
            # If the value is an array, we need to clone it
            if isinstance(value_t, ArrayType):
                self.emit_array_clone(value_t)

            element_type = array_t.element_type if hasattr(array_t, 'element_type') else IntType()
            self.emit.print_out(self.emit.emit_astore(element_type, o.frame))
        else:
            value_code, value_type = self.visit(node.value, Access(o.frame, o.sym))
            self.emit.print_out(value_code)
            
            # If the value is an array, we need to clone it
            if isinstance(value_type, ArrayType):
                self.emit_array_clone(value_type)

            if isinstance(node.lvalue, Identifier):
                var_name = node.lvalue.name
            elif hasattr(node.lvalue, 'name'):
                var_name = node.lvalue.name
            else:
                return o
                
            sym = next(filter(lambda x: x.name == var_name, o.sym), False)
            if sym and type(sym.value) is Index:
                store_code = self.emit.emit_write_var(sym.name, sym.type, sym.value.value, o.frame)
                self.emit.print_out(store_code)

        return o

    def visit_if_stmt(self, node: "IfStmt", o: SubBody = None):
        exp_c, exp_t = self.visit(node.condition, Access(o.frame, o.sym))
        self.emit.print_out(exp_c)

        false_label = o.frame.get_new_label()
        self.emit.print_out(self.emit.emit_if_false(false_label, o.frame))

        then_has_return = False
        if hasattr(node.then_stmt, 'statements'):
            for stmt in node.then_stmt.statements:
                if isinstance(stmt, ReturnStmt):
                    then_has_return = True
                    break
        elif isinstance(node.then_stmt, ReturnStmt):
            then_has_return = True

        self.visit(node.then_stmt, o)
        
        if node.elif_branches or node.else_stmt:
            end_label = o.frame.get_new_label()
            if not then_has_return:
                self.emit.print_out(self.emit.emit_goto(end_label, o.frame))
            
            self.emit.print_out(self.emit.emit_label(false_label, o.frame))
            
            for elif_condition, elif_block in node.elif_branches:
                elif_c, elif_t = self.visit(elif_condition, Access(o.frame, o.sym))
                self.emit.print_out(elif_c)
                
                elif_false_label = o.frame.get_new_label()
                self.emit.print_out(self.emit.emit_if_false(elif_false_label, o.frame))
                
                self.visit(elif_block, o)
                
                self.emit.print_out(self.emit.emit_goto(end_label, o.frame))
                
                self.emit.print_out(self.emit.emit_label(elif_false_label, o.frame))
            
            if node.else_stmt:
                self.visit(node.else_stmt, o)
            
            self.emit.print_out(self.emit.emit_label(end_label, o.frame))
        else:
            self.emit.print_out(self.emit.emit_label(false_label, o.frame))

        return o

    def visit_while_stmt(self, node: "WhileStmt", o: SubBody = None):
        o.frame.enter_loop()
        continue_label = o.frame.get_continue_label()
        break_label = o.frame.get_break_label()

        self.emit.print_out(self.emit.emit_label(continue_label, o.frame))

        exp_c, exp_t = self.visit(node.condition, Access(o.frame, o.sym))
        self.emit.print_out(exp_c)
        self.emit.print_out(self.emit.emit_if_false(break_label, o.frame))

        self.visit(node.body, o)
        self.emit.print_out(self.emit.emit_goto(continue_label, o.frame))
        self.emit.print_out(self.emit.emit_label(break_label, o.frame))

        o.frame.exit_loop()
        return o

    def visit_for_stmt(self, node: "ForStmt", o: SubBody = None):
        o.frame.enter_scope(False)
        from_label = o.frame.get_start_label()
        to_label = o.frame.get_end_label()

        iterable_code, iterable_type = self.visit(node.iterable, Access(o.frame, o.sym))
        self.emit.print_out(iterable_code)

        array_idx = o.frame.get_new_index()
        array_type = iterable_type
        counter_idx = o.frame.get_new_index()
        counter_type = self.convert_type_to_ast('int')

        if hasattr(array_type, 'element_type'):
            element_type = array_type.element_type
        else:
            element_type = self.convert_type_to_ast('int')

        var_idx = o.frame.get_new_index()

        self.emit.print_out(
            self.emit.emit_var(
                array_idx,
                "__array__",
                array_type,
                from_label,
                to_label,
            )
        )
        self.emit.print_out(
            self.emit.emit_var(
                counter_idx,
                "__counter__",
                counter_type,
                from_label,
                to_label,
            )
        )
        self.emit.print_out(
            self.emit.emit_var(
                var_idx,
                node.variable,
                element_type,
                from_label,
                to_label,
            )
        )
        
        self.emit.print_out(self.emit.emit_label(from_label, o.frame))
        
        self.emit.print_out(self.emit.emit_write_var("__array__", array_type, array_idx, o.frame))
        self.emit.print_out(self.emit.emit_push_const("0", counter_type, o.frame))
        self.emit.print_out(self.emit.emit_write_var("__counter__", counter_type, counter_idx, o.frame))

        var_symbol = Symbol(node.variable, element_type, Index(var_idx))
        new_env = SubBody(o.frame, [var_symbol] + o.sym)

        o.frame.enter_loop()
        continue_label = o.frame.get_continue_label()
        break_label = o.frame.get_break_label()
        loop_start = o.frame.get_new_label()

        self.emit.print_out(self.emit.emit_label(loop_start, o.frame))
        self.emit.print_out(self.emit.emit_read_var("__counter__", counter_type, counter_idx, o.frame))
        self.emit.print_out(self.emit.emit_read_var("__array__", array_type, array_idx, o.frame))
        self.emit.print_out("\tarraylength\n")
        o.frame.push()
        self.emit.print_out(self.emit.emit_re_op("<", counter_type, o.frame))
        self.emit.print_out(self.emit.emit_if_false(break_label, o.frame))

        self.emit.print_out(self.emit.emit_read_var("__array__", array_type, array_idx, o.frame))
        self.emit.print_out(self.emit.emit_read_var("__counter__", counter_type, counter_idx, o.frame))
        self.emit.print_out(self.emit.emit_aload(element_type, o.frame))
        self.emit.print_out(self.emit.emit_write_var(node.variable, element_type, var_idx, o.frame))

        self.visit(node.body, new_env)

        self.emit.print_out(self.emit.emit_goto(continue_label, o.frame))

        self.emit.print_out(self.emit.emit_label(continue_label, o.frame))
        self.emit.print_out(self.emit.emit_read_var("__counter__", counter_type, counter_idx, o.frame))
        self.emit.print_out(self.emit.emit_push_const("1", counter_type, o.frame))
        self.emit.print_out(self.emit.emit_add_op("+", counter_type, o.frame))
        self.emit.print_out(self.emit.emit_write_var("__counter__", counter_type, counter_idx, o.frame))

        self.emit.print_out(self.emit.emit_goto(loop_start, o.frame))

        self.emit.print_out(self.emit.emit_label(break_label, o.frame))

        self.emit.print_out(self.emit.emit_label(to_label, o.frame))

        o.frame.exit_loop()
        o.frame.exit_scope()
        return o

    def visit_return_stmt(self, node: "ReturnStmt", o: SubBody = None):
        if node.value:
            ret_c, ret_t = self.visit(node.value, Access(o.frame, o.sym))
            self.emit.print_out(ret_c)
            self.emit.print_out(self.emit.emit_return(ret_t, o.frame))
        else:
            self.emit.print_out(self.emit.emit_return(VoidType(), o.frame))
        return o

    def visit_break_stmt(self, node: "BreakStmt", o: SubBody = None):
        break_label = o.frame.get_break_label()
        self.emit.print_out(self.emit.emit_goto(break_label, o.frame))
        return o

    def visit_continue_stmt(self, node: "ContinueStmt", o: SubBody = None):
        continue_label = o.frame.get_continue_label()
        self.emit.print_out(self.emit.emit_goto(continue_label, o.frame))
        return o

    def visit_expr_stmt(self, node: "ExprStmt", o: SubBody = None):
        code, typ = self.visit(node.expr, Access(o.frame, o.sym))
        self.emit.print_out(code)
        return o

    def visit_block_stmt(self, node: "BlockStmt", o: SubBody = None):
        original_sym = o.sym

        o = reduce(lambda acc, cur: self.visit(cur, acc), node.statements, o)

        o.sym = original_sym
        return o


    def visit_id_lvalue(self, node: "IdLValue", o: Access = None):
        sym = next(
            filter(lambda x: x.name == node.name, o.sym),
            False,
        )

        if type(sym.value) is Index:
            code = self.emit.emit_write_var(
                sym.name, sym.type, sym.value.value, o.frame
            )

        return code, sym.type

    def visit_array_access_lvalue(self, node: "ArrayAccessLValue", o: Access = None):
        sym = next(filter(lambda x: x.name == node.array.name, o.sym), False)
        array_c, array_t = self.visit(node.array, Access(o.frame, o.sym))
        index_c, index_t = self.visit(node.index, Access(o.frame, o.sym))

        code = array_c + index_c + self.emit.emit_astore(array_t.element_type, o.frame)
        return code, array_t.element_type


    def visit_binary_op(self, node: "BinaryOp", o: Access = None):
        if node.operator == '>>' and isinstance(node.right, FunctionCall):
            left_c, left_t = self.visit(node.left, o)

            func_name = node.right.function.name
            func_sym = next(filter(lambda x: x.name == func_name, o.sym), False)
            class_name = func_sym.value.value

            code = left_c

            for arg in node.right.args:
                arg_c, arg_t = self.visit(arg, o)
                code += arg_c

            code += self.emit.emit_invoke_static(
                class_name + "/" + func_name, func_sym.type, o.frame
            )

            return code, func_sym.type.return_type
        elif node.operator == '>>' and isinstance(node.right, Identifier):
            left_c, left_t = self.visit(node.left, o)

            func_name = node.right.name
            func_sym = next(filter(lambda x: x.name == func_name, o.sym), False)
            class_name = func_sym.value.value

            code = left_c

            code += self.emit.emit_invoke_static(
                class_name + "/" + func_name, func_sym.type, o.frame
            )

            return code, func_sym.type.return_type
        else:
            left_c, left_t = self.visit(node.left, o)
            right_c, right_t = self.visit(node.right, o)

            result_type = self.convert_type_to_ast(left_t)
            if node.operator in ['+', '-', '*', '/', '%', '<', '<=', '>', '>=', '==', '!=']:
                left_is_int = (type(left_t) is IntType) or (isinstance(left_t, str) and left_t == 'int')
                left_is_float = (type(left_t) is FloatType) or (isinstance(left_t, str) and left_t == 'float')
                right_is_int = (type(right_t) is IntType) or (isinstance(right_t, str) and right_t == 'int')
                right_is_float = (type(right_t) is FloatType) or (isinstance(right_t, str) and right_t == 'float')

                if (left_is_float and right_is_int):
                    right_c += "\ti2f\n"
                    result_type = FloatType()
                elif (left_is_int and right_is_float):
                    left_c += "\ti2f\n"
                    result_type = FloatType()
                elif (left_is_float and right_is_float):
                    result_type = FloatType()
                elif (left_is_int and right_is_int):
                    result_type = IntType()

            if node.operator in ['+', '-']:
                if node.operator == '+' and (type(left_t) is StringType or type(right_t) is StringType):
                    frame = o.frame if o and hasattr(o, 'frame') else None
                    if frame is None:
                        raise RuntimeError("Frame is None in string concatenation")

                    left_conversion = ""
                    if type(left_t) is IntType or left_t == "int":
                        left_conversion = "\tinvokestatic java/lang/String/valueOf(I)Ljava/lang/String;\n"
                    elif type(left_t) is FloatType or left_t == "float":
                        left_conversion = "\tinvokestatic java/lang/String/valueOf(F)Ljava/lang/String;\n"
                    elif type(left_t) is BoolType or left_t == "bool":
                        left_conversion = "\tinvokestatic java/lang/String/valueOf(Z)Ljava/lang/String;\n"

                    right_conversion = ""
                    if type(right_t) is IntType or right_t == "int":
                        right_conversion = "\tinvokestatic java/lang/String/valueOf(I)Ljava/lang/String;\n"
                    elif type(right_t) is FloatType or right_t == "float":
                        right_conversion = "\tinvokestatic java/lang/String/valueOf(F)Ljava/lang/String;\n"
                    elif type(right_t) is BoolType or right_t == "bool":
                        right_conversion = "\tinvokestatic java/lang/String/valueOf(Z)Ljava/lang/String;\n"

                    frame.pop()
                    frame.pop()
                    frame.push()
                    return (left_c + left_conversion + right_c + right_conversion +
                           "\tinvokevirtual java/lang/String/concat(Ljava/lang/String;)Ljava/lang/String;\n"), StringType()
                else:
                    frame = o.frame if o and hasattr(o, 'frame') else None
                    if frame is None:
                        raise RuntimeError("Frame is None in arithmetic operation")
                    return left_c + right_c + self.emit.emit_add_op(node.operator, result_type, frame), result_type

            elif node.operator in ['*', '/', '%']:
                frame = o.frame if o and hasattr(o, 'frame') else None
                if frame is None:
                    raise RuntimeError("Frame is None in multiplication/division operation")
                if node.operator == '%':
                    return left_c + right_c + self.emit.emit_mod(frame), result_type
                else:
                    return left_c + right_c + self.emit.emit_mul_op(node.operator, result_type, frame), result_type

            elif node.operator in ['<', '<=', '>', '>=', '==', '!=']:
                left_is_string = (type(left_t) is StringType) or (isinstance(left_t, str) and left_t == 'string')
                right_is_string = (type(right_t) is StringType) or (isinstance(right_t, str) and right_t == 'string')

                frame = o.frame if o and hasattr(o, 'frame') else None
                if frame is None:
                    raise RuntimeError("Frame is None in comparison operation")

                if left_is_string and right_is_string:
                    if node.operator == '==':
                        frame.pop()
                        frame.pop()
                        frame.push()
                        return (left_c + right_c +
                               "\tinvokevirtual java/lang/String/equals(Ljava/lang/Object;)Z\n"), BoolType()
                    elif node.operator == '!=':
                        frame.pop()
                        frame.pop()
                        frame.push()
                        return (left_c + right_c +
                               "\tinvokevirtual java/lang/String/equals(Ljava/lang/Object;)Z\n" +
                               "\ticonst_1\n\tixor\n"), BoolType()
                    else:
                        return left_c + right_c + self.emit.emit_re_op(node.operator, result_type, frame), BoolType()
                else:
                    return left_c + right_c + self.emit.emit_re_op(node.operator, result_type, frame), BoolType()

            elif node.operator in ['&&', '||']:
                frame = o.frame if o and hasattr(o, 'frame') else None
                if frame is None:
                    raise RuntimeError("Frame is None in logical operation")
                if node.operator == '&&':
                    return left_c + right_c + self.emit.emit_and_op(frame), BoolType()
                else:
                    return left_c + right_c + self.emit.emit_or_op(frame), BoolType()

            return left_c + right_c, result_type

    def visit_unary_op(self, node: "UnaryOp", o: Access = None):
        exp_c, exp_t = self.visit(node.operand, o)

        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in unary operation")

        if node.operator == '-':
            return exp_c + self.emit.emit_neg_op(exp_t, frame), exp_t
        elif node.operator == '!':
            return exp_c + self.emit.emit_not(exp_t, frame), exp_t

        return exp_c, exp_t

    def visit_function_call(self, node: "FunctionCall", o: Access = None):
        function_name = node.function.name

        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in function call")

        if function_name == "len":
            if len(node.args) != 1:
                raise RuntimeError("len() function requires exactly one argument")

            array_c, array_t = self.visit(node.args[0], Access(frame, o.sym))

            code = array_c + "\tarraylength\n"
            frame.push()

            return code, IntType()

        function_symbol = next(filter(lambda x: x.name == function_name, o.sym), False)
        if not function_symbol:
            raise RuntimeError(f"Unknown function: {function_name}")

        class_name = function_symbol.value.value
        argument_codes = []

        if function_name == "print" and len(node.args) == 1:
            arg_c, arg_t = self.visit(node.args[0], Access(frame, o.sym))

            if type(arg_t) is IntType or arg_t == "int":
                arg_c += "\tinvokestatic java/lang/String/valueOf(I)Ljava/lang/String;\n"
            elif type(arg_t) is FloatType or arg_t == "float":
                arg_c += "\tinvokestatic java/lang/String/valueOf(F)Ljava/lang/String;\n"
            elif type(arg_t) is BoolType or arg_t == "bool":
                arg_c += "\tinvokestatic java/lang/String/valueOf(Z)Ljava/lang/String;\n"

            argument_codes = [arg_c]
        else:
            for argument in node.args:
                ac, at = self.visit(argument, Access(frame, o.sym))
                argument_codes += [ac]

        return (
            "".join(argument_codes)
            + self.emit.emit_invoke_static(
                class_name + "/" + function_name, function_symbol.type, frame
            ),
            function_symbol.type.return_type,
        )

    def visit_array_access(self, node: "ArrayAccess", o: Access = None):
        array_c, array_t = self.visit(node.array, o)
        index_c, index_t = self.visit(node.index, o)

        if hasattr(array_t, 'element_type'):
            element_type = self.convert_type_to_ast(array_t.element_type)
        else:
            if isinstance(array_t, str) and array_t.startswith('[') and ';' in array_t:
                element_type_str = array_t.split(';')[0][1:]
                element_type = self.convert_type_to_ast(element_type_str)
            else:
                element_type = IntType()

        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in array access")

        code = array_c + index_c + self.emit.emit_aload(element_type, frame)
        return code, element_type

    def visit_array_literal(self, node: "ArrayLiteral", o: Access = None):
        if node.elements:
            first_elem_c, first_elem_t = self.visit(node.elements[0], o)
            element_type = self.convert_type_to_ast(first_elem_t)
        else:
            element_type = IntType()

        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in array literal")

        code = self.emit.emit_push_iconst(len(node.elements), frame)
        code += self.emit_array_creation(element_type, frame)

        for i, elem in enumerate(node.elements):
            code += self.emit.emit_dup(frame)
            code += self.emit.emit_push_iconst(i, frame)
            elem_c, elem_t = self.visit(elem, o)
            code += elem_c
            code += self.emit.emit_astore(element_type, frame)

        return code, ArrayType(element_type, 1)

    def visit_identifier(self, node: "Identifier", o: Access = None):
        sym = next(filter(lambda x: x.name == node.name, o.sym), False)

        if not sym:
            raise RuntimeError(f"Unknown identifier: {node.name}")

        if type(sym.value) is Index:
            frame = o.frame if o and hasattr(o, 'frame') else None
            if frame is None:
                raise RuntimeError("Frame is None in identifier access")
            code = self.emit.emit_read_var(sym.name, sym.type, sym.value.value, frame)
            return code, sym.type
        else:
            frame = o.frame if o and hasattr(o, 'frame') else None
            if frame is None:
                raise RuntimeError("Frame is None in constant access")

            if hasattr(sym, 'is_global') and sym.is_global:
                code = self.emit.emit_get_static(f"HLang/{sym.name}", sym.type, frame)
                return code, sym.type

            if isinstance(sym.value, IntegerLiteral):
                return self.emit.emit_push_iconst(sym.value.value, frame), IntType()
            elif isinstance(sym.value, FloatLiteral):
                return self.emit.emit_push_fconst(str(sym.value.value), frame), FloatType()
            elif isinstance(sym.value, StringLiteral):
                return self.emit.emit_push_const('"' + sym.value.value + '"', StringType(), frame), StringType()
            elif isinstance(sym.value, BooleanLiteral):
                return self.emit.emit_push_iconst("true" if sym.value.value else "false", frame), BoolType()
            elif hasattr(sym.value, '__class__') and sym.value.__class__.__name__ == 'ArrayLiteral':
                return self.visit_array_literal(sym.value, o)
            else:
                if not isinstance(sym.value, (int, float, bool, str)):
                    code = self.emit.emit_get_static(f"HLang/{sym.name}", sym.type, frame)
                    return code, sym.type
                
                if isinstance(sym.value, int):
                    return self.emit.emit_push_iconst(sym.value, frame), IntType()
                elif isinstance(sym.value, bool):
                    return self.emit.emit_push_iconst("true" if sym.value else "false", frame), BoolType()
                else:
                    return self.emit.emit_push_iconst(str(sym.value), frame), sym.type

        return "", sym.type


    def visit_integer_literal(self, node: "IntegerLiteral", o: Access = None):
        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in integer literal")
        return self.emit.emit_push_iconst(node.value, frame), IntType()

    def visit_float_literal(self, node: "FloatLiteral", o: Access = None):
        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in float literal")
        return self.emit.emit_push_fconst(str(node.value), frame), FloatType()

    def visit_boolean_literal(self, node: "BooleanLiteral", o: Access = None):
        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in boolean literal")
        return self.emit.emit_push_iconst("true" if node.value else "false", frame), BoolType()

    def visit_string_literal(self, node: "StringLiteral", o: Any = None):
        frame = o.frame if o and hasattr(o, 'frame') else None
        if frame is None:
            raise RuntimeError("Frame is None in string literal")
        return (
            self.emit.emit_push_const('"' + node.value + '"', StringType(), frame),
            StringType(),
        )
