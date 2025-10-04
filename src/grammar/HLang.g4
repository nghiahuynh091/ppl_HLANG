grammar HLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}
program: (vardecl | funcdecl)+ EOF; 


mtype: primitiveType | arrayType;

primitiveType: INT | FLOAT | BOOL | STRING | VOID;

arrayType: LSB mtype SM INTLIT RSB;

vardecl: mutadecl | constdecl;

elementdecl: identifier (TYPE_ANNOTATION_OP mtype)? ASSIGN_OP expr SM;

mutadecl: LET elementdecl;


constdecl: CONST elementdecl;





primaryExpr: INTLIT | FLOATLIT | TRUE | FALSE | STRINGLIT | identifier | arrayLiteral | LP expr RP;

// Allow type keywords to be used as identifiers in expression contexts
identifier: IDENTIFIER | INT | FLOAT | BOOL | STRING;

expr: orExpr pipelineTail;
pipelineTail: PIPELINE orExpr pipelineTail | ;

orExpr: andExpr orTail;
orTail: OR andExpr orTail | ;

andExpr: equalityExpr andTail;
andTail: AND equalityExpr andTail | ;

equalityExpr: relationalExpr equalityTail;
equalityTail: EQ relationalExpr equalityTail | NE relationalExpr equalityTail | ;

relationalExpr: additiveExpr relationalTail;
relationalTail: LT additiveExpr relationalTail | LE additiveExpr relationalTail | GT additiveExpr relationalTail | GE additiveExpr relationalTail | ;

additiveExpr: multiplicativeExpr additiveTail;
additiveTail: ADD multiplicativeExpr additiveTail | SUB multiplicativeExpr additiveTail | ;

multiplicativeExpr: unaryExpr multiplicativeTail;
multiplicativeTail: MUL unaryExpr multiplicativeTail | DIV unaryExpr multiplicativeTail | MOD unaryExpr multiplicativeTail | ;

unaryExpr: NOT unaryExpr | SUB unaryExpr | ADD unaryExpr | postfixExpr;

postfixExpr: primaryExpr postfixTail;
postfixTail: LP exprList RP postfixTail | LP RP postfixTail | LSB expr RSB postfixTail | ;

arrayAccess: identifier arrayAccessTail;
arrayAccessTail: LSB expr RSB arrayAccessTail | LSB expr RSB;

arrayLiteral: LSB exprList RSB | LSB RSB;

exprList: expr exprTail;
exprTail: CM expr exprTail | ;


stmt: mutadecl | assignStmt SM | exprStmt SM |  ifStmt | whileStmt | forStmt | returnStmt SM | breakStmt SM | continueStmt SM | blockStmt;
blockStmt: LB stmtlist RB;
stmtlist: stmt stmtlist | ;


exprStmt: expr;

assignStmt: lvalue ASSIGN_OP expr;
lvalue: identifier | arrayAccess;

ifStmt: IF LP expr RP blockStmt elseIfChain;
elseIfChain: ELSE IF LP expr RP blockStmt elseIfChain | ELSE blockStmt | ;

whileStmt: WHILE LP expr RP blockStmt;
forStmt: FOR LP identifier IN expr RP blockStmt;
returnStmt: RETURN expr?;
breakStmt: BREAK;
continueStmt: CONTINUE;


funcdecl: FUNC identifier paradecl FUNC_RETURN_OP mtype blockStmt;

paradecl: LP (paralist)? RP;
paralist: para paratail | para;
paratail: CM para paratail | ;
para : identifier TYPE_ANNOTATION_OP mtype;


BOOL : 'bool';
INT : 'int';
FLOAT : 'float';
STRING : 'string';
VOID : 'void';
IF : 'if';
ELSE : 'else';
WHILE : 'while';
FOR : 'for';
RETURN : 'return';
BREAK : 'break';
CONTINUE : 'continue';
LET: 'let';
CONST: 'const';
FUNC: 'func';
TRUE: 'true';
FALSE: 'false';
IN: 'in';


fragment LETTER: [a-zA-Z_]+;
fragment DIGIT: [0-9];
fragment DIGITS: DIGIT+;
fragment EXPO: [eE][+\-]? DIGITS;
fragment DECIMAL: '.' DIGIT*;
fragment ESC_SEQ: '\\' [ntr"\\];

INTLIT: DIGITS;
FLOATLIT: DIGITS DECIMAL (EXPO)?;

IDENTIFIER: LETTER (LETTER | DIGIT)*;

STRINGLIT: '"' ( ESC_SEQ | ~["\\] )* '"' {self.text = self.text[1:-1]};

COMMENT: '//' ~[\r\n]* -> skip;
BLOCK_COMMENT: '/*' .*? '*/' -> skip;

// Operators
ADD: '+';
SUB: '-';
MUL: '*';
DIV: '/';
MOD: '%';
EQ: '==';
NE: '!=';
LT: '<';
LE: '<=';
GT: '>';
GE: '>=';
ASSIGN_OP: '=' ;

AND: '&&';
OR: '||';
NOT: '!';

TYPE_ANNOTATION_OP: ':' ;
FUNC_RETURN_OP: '->' ;
PIPELINE: '>>';
LP: '(';
RP: ')';
LB: '{';
RB: '}';
LSB: '[';
RSB: ']';
CM: ',';
SM: ';';
DOT: '.'; 




WS : [ \t\r\n]+ -> skip ; // skip spaces, tabs, newlines 

UNCLOSE_STRING: '"'( ~[\\"\r\n\t] | ESC_SEQ )*EOF?{
    y = str(self.text)
    raise UncloseString(y[1:])
};

ILLEGAL_ESCAPE: '"'( ~[\\"\r\n\t] | ESC_SEQ )*('\\'(~[ntr"\\])){
    y = str(self.text)
    raise IllegalEscape(y[1:])
};

ERROR_CHAR: .{
    raise ErrorToken(self.text);
};