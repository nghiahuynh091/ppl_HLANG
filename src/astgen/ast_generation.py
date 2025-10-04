"""
AST Generation module for HLang programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.HLangVisitor import HLangVisitor
from build.HLangParser import HLangParser
from src.utils.nodes import *


class ASTGeneration(HLangVisitor):
    """
    AST Generation visitor that converts ANTLR parse trees into AST nodes.
    """

    def visitProgram(self, ctx: HLangParser.ProgramContext):
        """Visit program rule: program: (vardecl | funcdecl)+ EOF;"""
        consts = []
        funcs = []
        
        for child in ctx.children[:-1]:  # Exclude EOF
            if isinstance(child, HLangParser.VardeclContext):
                decl = self.visit(child)
                if isinstance(decl, ConstDecl):
                    consts.append(decl)
            elif isinstance(child, HLangParser.FuncdeclContext):
                func = self.visit(child)
                funcs.append(func)
        
        return Program(consts, funcs)

    def visitVardecl(self, ctx: HLangParser.VardeclContext):
        """Visit vardecl rule: vardecl: mutadecl | constdecl;"""
        return self.visitChildren(ctx)

    def visitMutadecl(self, ctx: HLangParser.MutadeclContext):
        """Visit mutadecl rule: mutadecl: LET elementdecl;"""
        element_decl = self.visit(ctx.elementdecl())
        # Convert to VarDecl
        name, mtype, expr = element_decl
        return VarDecl(name, mtype, expr)

    def visitConstdecl(self, ctx: HLangParser.ConstdeclContext):
        """Visit constdecl rule: constdecl: CONST elementdecl;"""
        element_decl = self.visit(ctx.elementdecl())
        # Convert to ConstDecl
        name, mtype, expr = element_decl
        return ConstDecl(name, mtype, expr)

    def visitIdentifier(self, ctx: HLangParser.IdentifierContext):
        """Visit identifier rule: identifier: IDENTIFIER | INT | FLOAT | BOOL | STRING;"""
        if ctx.IDENTIFIER():
            return ctx.IDENTIFIER().getText()
        elif ctx.INT():
            return ctx.INT().getText()
        elif ctx.FLOAT():
            return ctx.FLOAT().getText()
        elif ctx.BOOL():
            return ctx.BOOL().getText()
        elif ctx.STRING():
            return ctx.STRING().getText()

    def visitElementdecl(self, ctx: HLangParser.ElementdeclContext):
        """Visit elementdecl rule: identifier (TYPE_ANNOTATION_OP mtype)? ASSIGN_OP expr SM;"""
        name = self.visit(ctx.identifier())
        
        # Check if type annotation exists
        mtype = None
        if ctx.mtype():
            mtype = self.visit(ctx.mtype())
        
        expr = self.visit(ctx.expr())
        
        return (name, mtype, expr)

    def visitMtype(self, ctx: HLangParser.MtypeContext):
        """Visit mtype rule: mtype: primitiveType | arrayType;"""
        return self.visitChildren(ctx)

    def visitPrimitiveType(self, ctx: HLangParser.PrimitiveTypeContext):
        """Visit primitiveType rule: primitiveType: INT | FLOAT | BOOL | STRING | VOID;"""
        return ctx.getText()

    def visitArrayType(self, ctx: HLangParser.ArrayTypeContext):
        """Visit arrayType rule: arrayType: LSB mtype SM INTLIT RSB;"""
        element_type = self.visit(ctx.mtype())
        size = int(ctx.INTLIT().getText())
        return ArrayType(element_type, size)

    def visitPrimaryExpr(self, ctx: HLangParser.PrimaryExprContext):
        """Visit primaryExpr rule: INTLIT | FLOATLIT | TRUE | FALSE | STRINGLIT | identifier | arrayLiteral | LP expr RP;"""
        if ctx.INTLIT():
            return IntegerLiteral(int(ctx.INTLIT().getText()))
        elif ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        elif ctx.TRUE():
            return BooleanLiteral(True)
        elif ctx.FALSE():
            return BooleanLiteral(False)
        elif ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())
        elif ctx.identifier():
            return Identifier(self.visit(ctx.identifier()))
        elif ctx.arrayLiteral():
            return self.visit(ctx.arrayLiteral())
        elif ctx.expr():  # Parenthesized expression
            return self.visit(ctx.expr())

    def visitExpr(self, ctx: HLangParser.ExprContext):
        """Visit expr rule: expr: orExpr pipelineTail;"""
        left = self.visit(ctx.orExpr())
        return self.visit_pipeline_tail(left, ctx.pipelineTail())

    def visit_pipeline_tail(self, left, ctx):
        """Helper to handle pipeline tail: PIPELINE orExpr pipelineTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        right = self.visit(ctx.orExpr())
        result = BinaryOp(left, ">>", right)
        return self.visit_pipeline_tail(result, ctx.pipelineTail())

    def visitPipelineTail(self, ctx: HLangParser.PipelineTailContext):
        """This should not be called directly - use visit_pipeline_tail helper"""
        return None

    def visitOrExpr(self, ctx: HLangParser.OrExprContext):
        """Visit orExpr rule: orExpr: andExpr orTail;"""
        left = self.visit(ctx.andExpr())
        return self.visit_or_tail(left, ctx.orTail())

    def visit_or_tail(self, left, ctx):
        """Helper to handle or tail: OR andExpr orTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        right = self.visit(ctx.andExpr())
        result = BinaryOp(left, "||", right)
        return self.visit_or_tail(result, ctx.orTail())

    def visitOrTail(self, ctx: HLangParser.OrTailContext):
        """This should not be called directly - use visit_or_tail helper"""
        return None

    def visitAndExpr(self, ctx: HLangParser.AndExprContext):
        """Visit andExpr rule: andExpr: equalityExpr andTail;"""
        left = self.visit(ctx.equalityExpr())
        return self.visit_and_tail(left, ctx.andTail())

    def visit_and_tail(self, left, ctx):
        """Helper to handle and tail: AND equalityExpr andTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        right = self.visit(ctx.equalityExpr())
        result = BinaryOp(left, "&&", right)
        return self.visit_and_tail(result, ctx.andTail())

    def visitAndTail(self, ctx: HLangParser.AndTailContext):
        """This should not be called directly - use visit_and_tail helper"""
        return None

    def visitEqualityExpr(self, ctx: HLangParser.EqualityExprContext):
        """Visit equalityExpr rule: equalityExpr: relationalExpr equalityTail;"""
        left = self.visit(ctx.relationalExpr())
        return self.visit_equality_tail(left, ctx.equalityTail())

    def visit_equality_tail(self, left, ctx):
        """Helper to handle equality tail: EQ relationalExpr equalityTail | NE relationalExpr equalityTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        if ctx.EQ():
            op = "=="
        elif ctx.NE():
            op = "!="
        else:
            return left
        
        right = self.visit(ctx.relationalExpr())
        result = BinaryOp(left, op, right)
        return self.visit_equality_tail(result, ctx.equalityTail())

    def visitEqualityTail(self, ctx: HLangParser.EqualityTailContext):
        """This should not be called directly - use visit_equality_tail helper"""
        return None

    def visitRelationalExpr(self, ctx: HLangParser.RelationalExprContext):
        """Visit relationalExpr rule: relationalExpr: additiveExpr relationalTail;"""
        left = self.visit(ctx.additiveExpr())
        return self.visit_relational_tail(left, ctx.relationalTail())

    def visit_relational_tail(self, left, ctx):
        """Helper to handle relational tail: LT additiveExpr relationalTail | LE additiveExpr relationalTail | GT additiveExpr relationalTail | GE additiveExpr relationalTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        # Determine operator
        if ctx.LT():
            op = "<"
        elif ctx.LE():
            op = "<="
        elif ctx.GT():
            op = ">"
        elif ctx.GE():
            op = ">="
        else:
            return left
        
        right = self.visit(ctx.additiveExpr())
        result = BinaryOp(left, op, right)
        
        return self.visit_relational_tail(result, ctx.relationalTail())

    def visitAdditiveExpr(self, ctx: HLangParser.AdditiveExprContext):
        """Visit additiveExpr rule: additiveExpr: multiplicativeExpr additiveTail;"""
        left = self.visit(ctx.multiplicativeExpr())
        return self.visit_additive_tail(left, ctx.additiveTail())

    def visit_additive_tail(self, left, ctx):
        """Helper to handle additive tail: ADD multiplicativeExpr additiveTail | SUB multiplicativeExpr additiveTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        # Determine operator
        if ctx.ADD():
            op = "+"
        elif ctx.SUB():
            op = "-"
        else:
            return left
        
        right = self.visit(ctx.multiplicativeExpr())
        result = BinaryOp(left, op, right)
        
        return self.visit_additive_tail(result, ctx.additiveTail())

    def visitMultiplicativeExpr(self, ctx: HLangParser.MultiplicativeExprContext):
        """Visit multiplicativeExpr rule: multiplicativeExpr: unaryExpr multiplicativeTail;"""
        left = self.visit(ctx.unaryExpr())
        return self.visit_multiplicative_tail(left, ctx.multiplicativeTail())

    def visit_multiplicative_tail(self, left, ctx):
        """Helper to handle multiplicative tail: MUL unaryExpr multiplicativeTail | DIV unaryExpr multiplicativeTail | MOD unaryExpr multiplicativeTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        # Determine operator
        if ctx.MUL():
            op = "*"
        elif ctx.DIV():
            op = "/"
        elif ctx.MOD():
            op = "%"
        else:
            return left
        
        right = self.visit(ctx.unaryExpr())
        result = BinaryOp(left, op, right)
        
        return self.visit_multiplicative_tail(result, ctx.multiplicativeTail())

    def visitMultiplicativeTail(self, ctx: HLangParser.MultiplicativeTailContext):
        """This should not be called directly - use visit_multiplicative_tail helper"""
        return None

    def visitUnaryExpr(self, ctx: HLangParser.UnaryExprContext):
        """Visit unaryExpr rule: unaryExpr: NOT unaryExpr | SUB unaryExpr | ADD unaryExpr | postfixExpr;"""
        if ctx.NOT():
            operand = self.visit(ctx.unaryExpr())
            return UnaryOp("!", operand)
        elif ctx.SUB():
            operand = self.visit(ctx.unaryExpr())
            return UnaryOp("-", operand)
        elif ctx.ADD():
            operand = self.visit(ctx.unaryExpr())
            return UnaryOp("+", operand)
        else:
            return self.visit(ctx.postfixExpr())

    def visitPostfixExpr(self, ctx: HLangParser.PostfixExprContext):
        """Visit postfixExpr rule: postfixExpr: primaryExpr postfixTail;"""
        left = self.visit(ctx.primaryExpr())
        return self.visit_postfix_tail(left, ctx.postfixTail())

    def visit_postfix_tail(self, left, ctx):
        """Helper to handle postfix tail: LP exprList RP postfixTail | LP RP postfixTail | LSB expr RSB postfixTail | ;"""
        if not ctx or not ctx.children:
            return left
        
        # Check for function call
        if ctx.LP():
            if ctx.exprList():
                args = self.visit(ctx.exprList())
            else:
                args = []
            result = FunctionCall(left, args)
            
            return self.visit_postfix_tail(result, ctx.postfixTail())
        
        # Check for array access
        elif ctx.LSB():
            index = self.visit(ctx.expr())
            result = ArrayAccess(left, index)
            
            return self.visit_postfix_tail(result, ctx.postfixTail())
        
        return left

    def visitPostfixTail(self, ctx: HLangParser.PostfixTailContext):
        """This should not be called directly - use visit_postfix_tail helper"""
        return None

    def visitArrayAccess(self, ctx: HLangParser.ArrayAccessContext):
        """Visit arrayAccess rule: arrayAccess: identifier arrayAccessTail;"""
        array = Identifier(self.visit(ctx.identifier()))
        return self.visit_array_access_tail(array, ctx.arrayAccessTail())

    def visit_array_access_tail(self, array, ctx):
        """Helper to handle array access tail: LSB expr RSB arrayAccessTail | LSB expr RSB;"""
        if not ctx:
            return array
        
        index = self.visit(ctx.expr())
        result = ArrayAccess(array, index)
        
        # Check if there's more array access
        if ctx.arrayAccessTail():
            return self.visit_array_access_tail(result, ctx.arrayAccessTail())
        
        return result

    def visitArrayAccessTail(self, ctx: HLangParser.ArrayAccessTailContext):
        """This should not be called directly - use visit_array_access_tail helper"""
        return None

    def visitArrayLiteral(self, ctx: HLangParser.ArrayLiteralContext):
        """Visit arrayLiteral rule: arrayLiteral: LSB exprList RSB | LSB RSB;"""
        if ctx.exprList():
            elements = self.visit(ctx.exprList())
        else:
            elements = []
        return ArrayLiteral(elements)

    def visitExprList(self, ctx: HLangParser.ExprListContext):
        """Visit exprList rule: exprList: expr exprTail;"""
        expressions = [self.visit(ctx.expr())]
        
        tail = ctx.exprTail()
        while tail and tail.children:
            expressions.append(self.visit(tail.expr()))
            tail = tail.exprTail()
        
        return expressions

    def visitExprTail(self, ctx: HLangParser.ExprTailContext):
        """This should not be called directly - handled in visitExprList"""
        return None

    def visitStmt(self, ctx: HLangParser.StmtContext):
        """Visit stmt rule: stmt: mutadecl | assignStmt SM | exprStmt SM | ifStmt | whileStmt | forStmt | returnStmt SM | breakStmt SM | continueStmt SM | blockStmt;"""
        if ctx.mutadecl():
            return self.visit(ctx.mutadecl())
        elif ctx.assignStmt():
            return self.visit(ctx.assignStmt())
        elif ctx.exprStmt():
            return self.visit(ctx.exprStmt())
        elif ctx.ifStmt():
            return self.visit(ctx.ifStmt())
        elif ctx.whileStmt():
            return self.visit(ctx.whileStmt())
        elif ctx.forStmt():
            return self.visit(ctx.forStmt())
        elif ctx.returnStmt():
            return self.visit(ctx.returnStmt())
        elif ctx.breakStmt():
            return self.visit(ctx.breakStmt())
        elif ctx.continueStmt():
            return self.visit(ctx.continueStmt())
        elif ctx.blockStmt():
            return self.visit(ctx.blockStmt())

    def visitBlockStmt(self, ctx: HLangParser.BlockStmtContext):
        """Visit blockStmt rule: blockStmt: LB stmtlist RB;"""
        statements = self.visit(ctx.stmtlist())
        return BlockStmt(statements)

    def visitStmtlist(self, ctx: HLangParser.StmtlistContext):
        """Visit stmtlist rule: stmtlist: stmt stmtlist | ;"""
        statements = []
        
        current = ctx
        while current and current.children:
            if current.stmt():
                statements.append(self.visit(current.stmt()))
            current = current.stmtlist()
        
        return statements

    def visitExprStmt(self, ctx: HLangParser.ExprStmtContext):
        """Visit exprStmt rule: exprStmt: expr;"""
        return ExprStmt(self.visit(ctx.expr()))

    def visitAssignStmt(self, ctx: HLangParser.AssignStmtContext):
        """Visit assignStmt rule: assignStmt: lvalue ASSIGN_OP expr;"""
        lvalue = self.visit(ctx.lvalue())
        expr = self.visit(ctx.expr())
        return Assignment(lvalue, expr)

    def visitLvalue(self, ctx: HLangParser.LvalueContext):
        """Visit lvalue rule: lvalue: identifier | arrayAccess;"""
        if ctx.identifier():
            return IdLValue(self.visit(ctx.identifier()))
        elif ctx.arrayAccess():
            array_access = self.visit(ctx.arrayAccess())
            return ArrayAccessLValue(array_access.array, array_access.index)

    def visitIfStmt(self, ctx: HLangParser.IfStmtContext):
        """Visit ifStmt rule: ifStmt: IF LP expr RP blockStmt elseIfChain;"""
        condition = self.visit(ctx.expr())
        then_stmt = self.visit(ctx.blockStmt())
        elif_branches, else_stmt = self.visit_else_if_chain_full(ctx.elseIfChain())
        
        return IfStmt(condition, then_stmt, elif_branches, else_stmt)

    def visit_else_if_chain_full(self, ctx):
        """Helper to handle elseIfChain rule and return both elif_branches and else_stmt"""
        elif_branches = []
        else_stmt = None
        
        current = ctx
        while current and current.children:
            if current.ELSE() and current.IF():  # else if
                condition = self.visit(current.expr())
                then_stmt = self.visit(current.blockStmt())
                elif_branches.append((condition, then_stmt))
                current = current.elseIfChain()
            elif current.ELSE():  # else
                else_stmt = self.visit(current.blockStmt())
                break
            else:
                break
        
        return elif_branches, else_stmt

    def visitElseIfChain(self, ctx: HLangParser.ElseIfChainContext):
        """This should not be called directly - use visit_else_if_chain helper"""
        return None

    def visitWhileStmt(self, ctx: HLangParser.WhileStmtContext):
        """Visit whileStmt rule: whileStmt: WHILE LP expr RP blockStmt;"""
        condition = self.visit(ctx.expr())
        body = self.visit(ctx.blockStmt())
        return WhileStmt(condition, body)

    def visitForStmt(self, ctx: HLangParser.ForStmtContext):
        """Visit forStmt rule: forStmt: FOR LP identifier IN expr RP blockStmt;"""
        variable = self.visit(ctx.identifier())
        iterable = self.visit(ctx.expr())
        body = self.visit(ctx.blockStmt())
        return ForStmt(variable, iterable, body)

    def visitReturnStmt(self, ctx: HLangParser.ReturnStmtContext):
        """Visit returnStmt rule: returnStmt: RETURN expr?;"""
        if ctx.expr():
            return ReturnStmt(self.visit(ctx.expr()))
        else:
            return ReturnStmt()

    def visitBreakStmt(self, ctx: HLangParser.BreakStmtContext):
        """Visit breakStmt rule: breakStmt: BREAK;"""
        return BreakStmt()

    def visitContinueStmt(self, ctx: HLangParser.ContinueStmtContext):
        """Visit continueStmt rule: continueStmt: CONTINUE;"""
        return ContinueStmt()

    def visitFuncdecl(self, ctx: HLangParser.FuncdeclContext):
        """Visit funcdecl rule: funcdecl: FUNC identifier paradecl FUNC_RETURN_OP mtype blockStmt;"""
        name = self.visit(ctx.identifier())
        params = self.visit(ctx.paradecl())
        return_type = self.visit(ctx.mtype())
        body = self.visit(ctx.blockStmt())
        
        return FuncDecl(name, params, return_type, body.statements)

    def visitParadecl(self, ctx: HLangParser.ParadeclContext):
        """Visit paradecl rule: paradecl: LP (paralist)? RP;"""
        if ctx.paralist():
            return self.visit(ctx.paralist())
        else:
            return []

    def visitParalist(self, ctx: HLangParser.ParalistContext):
        """Visit paralist rule: paralist: para paratail | para;"""
        params = [self.visit(ctx.para())]
        
        tail = ctx.paratail()
        while tail and tail.children:
            params.append(self.visit(tail.para()))
            tail = tail.paratail()
        
        return params

    def visitParatail(self, ctx: HLangParser.ParatailContext):
        """This should not be called directly - handled in visitParalist"""
        return None

    def visitPara(self, ctx: HLangParser.ParaContext):
        """Visit para rule: para: identifier TYPE_ANNOTATION_OP mtype;"""
        name = self.visit(ctx.identifier())
        param_type = self.visit(ctx.mtype())
        return Param(name, param_type)