from src.utils.nodes import *

from utils import CodeGenerator


def test_001():
    """Test boolean comparison with bool2str"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [FunctionCall(Identifier("bool2str"), [BinaryOp(BooleanLiteral(True), "==", BooleanLiteral(True))])]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_002():
    """Test unary NOT operation with bool2str"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [FunctionCall(Identifier("bool2str"), [UnaryOp("!", BooleanLiteral(False))])]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_003():
    """Test float literal handling"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("pi", FloatType(), FloatLiteral(3.14)),
                    ExprStmt(FunctionCall(Identifier("print"), [FunctionCall(Identifier("float2str"), [Identifier("pi")])]))
                ],
            )
        ],
    )
    expected = "3.14"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_004():
    """Test variable reassignment"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    Assignment(Identifier("a"), IntegerLiteral(2)),
                    ExprStmt(FunctionCall(Identifier("print"), [FunctionCall(Identifier("int2str"), [Identifier("a")])]))
                ],
            )
        ],
    )
    expected = "2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_005():
    """Test comprehensive emitter functionality"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    # Test all basic types
                    VarDecl("intVal", IntType(), IntegerLiteral(42)),
                    VarDecl("floatVal", FloatType(), FloatLiteral(3.14)),
                    VarDecl("boolVal", BoolType(), BooleanLiteral(True)),
                    VarDecl("strVal", StringType(), StringLiteral("hello")),
                    
                    # Test arithmetic operations
                    VarDecl("sum", IntType(), BinaryOp(Identifier("intVal"), "+", IntegerLiteral(8))),  # 42 + 8 = 50
                    
                    # Test unary operations
                    VarDecl("negated", IntType(), UnaryOp("-", Identifier("intVal"))),  # -42
                    
                    # Test logical operations
                    VarDecl("notVal", BoolType(), UnaryOp("!", Identifier("boolVal"))),  # !true = false
                    
                    # Print the sum to test
                    ExprStmt(FunctionCall(Identifier("print"), [FunctionCall(Identifier("int2str"), [Identifier("sum")])]))
                ],
            )
        ],
    )
    expected = "50"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_006():
    """Test variable reassignment using AST format"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    Assignment(IdLValue("a"), IntegerLiteral(2)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(Identifier("int2str"), [Identifier("a")])]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_007():
    """Test global constant with complex array access expression"""
    ast = Program(
        [
            ConstDecl("a", None, ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
            ConstDecl("b", None, ArrayAccess(Identifier("a"), ArrayAccess(Identifier("a"), IntegerLiteral(1))))
        ],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("b"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "3"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_008():
    """Test global constants with different primitive types"""
    ast = Program(
        [
            ConstDecl("a", None, StringLiteral("hello")),
            ConstDecl("b", None, BooleanLiteral(True)),
            ConstDecl("c", None, FloatLiteral(1.5))
        ],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(
                                BinaryOp(
                                    BinaryOp(StringLiteral(""), "+", Identifier("a")), 
                                    "+", 
                                    Identifier("b")
                                ), 
                                "+", 
                                Identifier("c")
                            )]
                        )
                    )
                ],
            )
        ],
    )
    expected = "hellotrue1.5"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_009():
    """Test if-else if-else chain"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    IfStmt(
                        BinaryOp(Identifier("a"), "==", IntegerLiteral(0)),
                        BlockStmt([
                            ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("0")]))
                        ]),
                        [
                            (BinaryOp(Identifier("a"), "==", IntegerLiteral(1)), 
                            BlockStmt([
                                ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("1")]))
                            ]))
                        ],
                        BlockStmt([
                            ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("2")]))
                        ])
                    )
                ],
            )
        ],
    )
    expected = "1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_010():
    """Test array assignment semantics (should create copy)"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(IntType(), 2), ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20)])),
                    VarDecl("b", ArrayType(IntType(), 2), Identifier("a")),
                    Assignment(ArrayAccessLValue(Identifier("b"), IntegerLiteral(1)), IntegerLiteral(2)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("b"), IntegerLiteral(1)))]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("a"), IntegerLiteral(1)))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2\n20"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_011():
    """Test 2D array access assignment (should create copy)"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(ArrayType(IntType(), 2), 2), 
                        ArrayLiteral([
                            ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20)]), 
                            ArrayLiteral([IntegerLiteral(30), IntegerLiteral(40)])
                        ])),
                    VarDecl("b", ArrayType(IntType(), 2), ArrayAccess(Identifier("a"), IntegerLiteral(0))),
                    Assignment(ArrayAccessLValue(Identifier("b"), IntegerLiteral(1)), IntegerLiteral(2)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("b"), IntegerLiteral(1)))]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(0)), IntegerLiteral(1)))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2\n20"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_012():
    """Test float array assignment semantics (should create copy)"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(FloatType(), 2), ArrayLiteral([FloatLiteral(10.0), FloatLiteral(20.0)])),
                    VarDecl("b", ArrayType(FloatType(), 2), Identifier("a")),
                    Assignment(ArrayAccessLValue(Identifier("b"), IntegerLiteral(1)), FloatLiteral(2.0)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(
                                Identifier("float2str"), 
                                [ArrayAccess(Identifier("b"), IntegerLiteral(1))]
                            )]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(
                                Identifier("float2str"), 
                                [ArrayAccess(Identifier("a"), IntegerLiteral(1))]
                            )]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2.0\n20.0"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_013():
    """Test 2D array element assignment with cloning"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(ArrayType(IntType(), 2), 2), 
                        ArrayLiteral([
                            ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20)]),
                            ArrayLiteral([IntegerLiteral(30), IntegerLiteral(40)])
                        ])),
                    VarDecl("b", ArrayType(ArrayType(IntType(), 2), 2), 
                        ArrayLiteral([
                            ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)]),
                            ArrayLiteral([IntegerLiteral(3), IntegerLiteral(4)])
                        ])),
                    Assignment(
                        ArrayAccessLValue(Identifier("b"), IntegerLiteral(0)),
                        ArrayAccess(Identifier("a"), IntegerLiteral(0))
                    ),
                    Assignment(
                        ArrayAccessLValue(
                            ArrayAccess(Identifier("b"), IntegerLiteral(0)), 
                            IntegerLiteral(1)
                        ),
                        IntegerLiteral(2)
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(
                                Identifier("int2str"), 
                                [ArrayAccess(
                                    ArrayAccess(Identifier("b"), IntegerLiteral(0)),
                                    IntegerLiteral(1)
                                )]
                            )]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(
                                Identifier("int2str"), 
                                [ArrayAccess(
                                    ArrayAccess(Identifier("a"), IntegerLiteral(0)),
                                    IntegerLiteral(1)
                                )]
                            )]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2\n20"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_014():
    """Test boolean 2D array element assignment with cloning"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(ArrayType(BoolType(), 2), 3), 
                        ArrayLiteral([
                            ArrayLiteral([BooleanLiteral(True), BooleanLiteral(False)]),
                            ArrayLiteral([BooleanLiteral(False), BooleanLiteral(True)]),
                            ArrayLiteral([BooleanLiteral(True), BooleanLiteral(True)])
                        ])),
                    Assignment(
                        ArrayAccessLValue(Identifier("a"), IntegerLiteral(0)),
                        ArrayAccess(Identifier("a"), IntegerLiteral(1))
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(
                                FunctionCall(
                                    Identifier("bool2str"), 
                                    [ArrayAccess(
                                        ArrayAccess(Identifier("a"), IntegerLiteral(0)),
                                        IntegerLiteral(0)
                                    )]
                                ),
                                "+",
                                FunctionCall(
                                    Identifier("bool2str"), 
                                    [ArrayAccess(
                                        ArrayAccess(Identifier("a"), IntegerLiteral(0)),
                                        IntegerLiteral(1)
                                    )]
                                )
                            )]
                        )
                    )
                ],
            )
        ],
    )
    expected = "falsetrue"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_015():
    """Test string concatenation with various types"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral("s"), "+", IntegerLiteral(1))]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral("s"), "+", FloatLiteral(1.0))]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral("s"), "+", BooleanLiteral(True))]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral("s"), "+", StringLiteral("s"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "s1\ns1.0\nstrue\nss"
    assert CodeGenerator().generate_and_run(ast) == expected

def test_016():
    """Test array assignment"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(IntType(), 3), 
                        ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    Assignment(ArrayAccess(Identifier("a"), IntegerLiteral(1)), IntegerLiteral(5)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(Identifier("int2str"), [ArrayAccess(Identifier("a"), IntegerLiteral(0))])]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(Identifier("int2str"), [ArrayAccess(Identifier("a"), IntegerLiteral(1))])]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(Identifier("int2str"), [ArrayAccess(Identifier("a"), IntegerLiteral(2))])]
                        )
                    )
                ],
            )
        ],
    )
    expected = "1\n5\n3"
    assert CodeGenerator().generate_and_run(ast) == expected

def test_017():
    """Test 2D array assignment"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(ArrayType(FloatType(), 2), 3), 
                        ArrayLiteral([
                            ArrayLiteral([FloatLiteral(1.1), FloatLiteral(2.2)]),
                            ArrayLiteral([FloatLiteral(3.3), FloatLiteral(4.4)]),
                            ArrayLiteral([FloatLiteral(5.5), FloatLiteral(6.6)])
                        ])),
                    Assignment(ArrayAccess(Identifier("a"), IntegerLiteral(0)), ArrayAccess(Identifier("a"), IntegerLiteral(1))),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(
                                BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("float2str"), [ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(0)), IntegerLiteral(0))])),
                                "+",
                                FunctionCall(Identifier("float2str"), [ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(0)), IntegerLiteral(1))])
                            )]
                        )
                    )
                ],
            )
        ],
    )
    expected = "3.34.4"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_018():
    """Test function with array parameter and return value"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(IntType(), 3),
                        ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    VarDecl("sum", IntType(), FunctionCall(Identifier("foo"), [Identifier("a"), IntegerLiteral(2)])),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"),
                            [BinaryOp(BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("a"), IntegerLiteral(0))), "+", Identifier("sum"))]
                        )
                    )
                ],
            ),
            FuncDecl(
                "foo",
                [Param("arr", ArrayType(IntType(), 3)), Param("value", IntType())],
                IntType(),
                [
                    ReturnStmt(
                        BinaryOp(
                            BinaryOp(
                                ArrayAccess(Identifier("arr"), IntegerLiteral(0)),
                                "+",
                                BinaryOp(ArrayAccess(Identifier("arr"), IntegerLiteral(1)), "*", IntegerLiteral(2))
                            ),
                            "+",
                            BinaryOp(ArrayAccess(Identifier("arr"), IntegerLiteral(2)), "*", IntegerLiteral(3))
                        )
                    )
                ],
            )
        ],
    )
    expected = "114"
    assert CodeGenerator().generate_and_run(ast) == expected

def test_019():
    """Test global variable"""
    ast = Program(
        [VarDecl("a", IntType(), IntegerLiteral(1))],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_020():
    """Test global array variable"""
    ast = Program(
        [VarDecl("a", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)]))],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("len"), [Identifier("a")]))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "3"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_021():
    """Test pipe operator with single parameter"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        BinaryOp(IntegerLiteral(1), ">>", Identifier("foo"))
                    )
                ],
            ),
            FuncDecl(
                "foo",
                [Param("a", IntType())],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_022():
    """Test pipe operator with partial application"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(
                        BinaryOp(IntegerLiteral(1), ">>", FunctionCall(Identifier("foo"), [IntegerLiteral(2)]))
                    )
                ],
            ),
            FuncDecl(
                "foo",
                [Param("a", IntType()), Param("b", IntType())],
                VoidType(),
                [
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(BinaryOp(StringLiteral(""), "+", Identifier("a")), "+", Identifier("b"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "12"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_023():
    """Test block scope - inner variable shadows outer"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    BlockStmt([
                        VarDecl("a", IntType(), IntegerLiteral(2))
                    ]),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_024():
    """Test block scope - print from both inner and outer"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    BlockStmt([
                        VarDecl("a", IntType(), IntegerLiteral(2)),
                        ExprStmt(
                            FunctionCall(
                                Identifier("print"), 
                                [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                            )
                        )
                    ]),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2\n1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_025():
    """Test block scope with different variable names"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("outer", IntType(), IntegerLiteral(1)),
                    BlockStmt([
                        VarDecl("inner", IntType(), IntegerLiteral(2)),
                        ExprStmt(
                            FunctionCall(
                                Identifier("print"), 
                                [BinaryOp(StringLiteral(""), "+", Identifier("inner"))]
                            )
                        )
                    ]),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("outer"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2\n1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_026():
    """Test simple variable declaration and print"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(2)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_027():
    """Test variable declaration inside block"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    BlockStmt([
                        VarDecl("a", IntType(), IntegerLiteral(2)),
                        ExprStmt(
                            FunctionCall(
                                Identifier("print"), 
                                [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                            )
                        )
                    ])
                ],
            )
        ],
    )
    expected = "2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_028():
    """Test multiple variables and string concatenation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    VarDecl("b", IntType(), IntegerLiteral(2)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [BinaryOp(StringLiteral(""), "+", Identifier("b"))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_029():
    """Test for loop with array and string concatenation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("array", ArrayType(IntType(), 2), ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20)])),
                    ForStmt(
                        "a",
                        Identifier("array"),
                        ExprStmt(
                            FunctionCall(
                                Identifier("print"), 
                                [BinaryOp(StringLiteral(""), "+", Identifier("a"))]
                            )
                        )
                    )
                ],
            )
        ],
    )
    expected = "10\n20"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_030():
    """Test for loop with array and direct print"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("array", ArrayType(IntType(), 2), ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20)])),
                    ForStmt(
                        "a",
                        Identifier("array"),
                        ExprStmt(
                            FunctionCall(
                                Identifier("print"), 
                                [Identifier("a")]
                            )
                        )
                    )
                ],
            )
        ],
    )
    expected = "10\n20"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_031():
    """Test nested array access"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(ArrayType(IntType(), 2), 2), 
                        ArrayLiteral([
                            ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)]),
                            ArrayLiteral([IntegerLiteral(3), IntegerLiteral(4)])
                        ])),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"),
                            [BinaryOp(StringLiteral(""), "+", 
                                    ArrayAccess(ArrayAccess(Identifier("arr"), IntegerLiteral(1)), IntegerLiteral(0)))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "3"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_032():
    """Test boolean array operations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("flags", ArrayType(BoolType(), 3), 
                        ArrayLiteral([BooleanLiteral(True), BooleanLiteral(False), BooleanLiteral(True)])),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"),
                            [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("flags"), IntegerLiteral(0)))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_033():
    """Test string array operations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("words", ArrayType(StringType(), 2), 
                        ArrayLiteral([StringLiteral("hello"), StringLiteral("world")])),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"),
                            [BinaryOp(ArrayAccess(Identifier("words"), IntegerLiteral(0)), "+", 
                                    BinaryOp(StringLiteral(" "), "+", ArrayAccess(Identifier("words"), IntegerLiteral(1))))]
                        )
                    )
                ],
            )
        ],
    )
    expected = "hello world"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_034():
    """Test nested function calls"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("mult_result", IntType(), FunctionCall(Identifier("multiply"), [IntegerLiteral(2), IntegerLiteral(3)])),
                    VarDecl("final_result", IntType(), FunctionCall(Identifier("add"), [Identifier("mult_result"), IntegerLiteral(4)])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("final_result"))]))
                ],
            ),
            FuncDecl(
                "multiply",
                [Param("a", IntType()), Param("b", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(Identifier("a"), "*", Identifier("b")))
                ],
            ),
            FuncDecl(
                "add",
                [Param("x", IntType()), Param("y", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(Identifier("x"), "+", Identifier("y")))
                ],
            )
        ],
    )
    expected = "10"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_035():
    """Test if-else with boolean expressions"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(5)),
                    IfStmt(
                        BinaryOp(Identifier("x"), ">", IntegerLiteral(3)),
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("greater")]))]),
                        [],
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("lesser")]))])
                    )
                ],
            )
        ],
    )
    expected = "greater"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_036():
    """Test while loop with counter"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("i", IntType(), IntegerLiteral(0)),
                    WhileStmt(
                        BinaryOp(Identifier("i"), "<", IntegerLiteral(3)),
                        BlockStmt([
                            ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("i"))])),
                            Assignment(Identifier("i"), BinaryOp(Identifier("i"), "+", IntegerLiteral(1)))
                        ])
                    )
                ],
            )
        ],
    )
    expected = "0\n1\n2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_037():
    """Test complex arithmetic expressions"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", IntType(), 
                        BinaryOp(
                            BinaryOp(IntegerLiteral(2), "+", IntegerLiteral(3)),
                            "*",
                            BinaryOp(IntegerLiteral(4), "-", IntegerLiteral(1))
                        )),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "15"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_038():
    """Test unary operators"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(5)),
                    VarDecl("y", IntType(), UnaryOp("-", Identifier("x"))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("y"))]))
                ],
            )
        ],
    )
    expected = "-5"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_039():
    """Test logical AND operation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(BooleanLiteral(True), "&&", BooleanLiteral(False))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "false"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_040():
    """Test logical OR operation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(BooleanLiteral(True), "||", BooleanLiteral(False))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_041():
    """Test logical NOT operation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(BooleanLiteral(False), "||", BooleanLiteral(False))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "false"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_042():
    """Test equality comparison"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(IntegerLiteral(5), "==", IntegerLiteral(5))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_043():
    """Test inequality comparison"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(IntegerLiteral(5), "!=", IntegerLiteral(3))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_044():
    """Test less than or equal comparison"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(IntegerLiteral(5), "<=", IntegerLiteral(5))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_045():
    """Test greater than or equal comparison"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", BoolType(), 
                        BinaryOp(IntegerLiteral(7), ">=", IntegerLiteral(5))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_046():
    """Test modulo operation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", IntType(), BinaryOp(IntegerLiteral(7), "%", IntegerLiteral(3))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_047():
    """Test division operation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", IntType(), BinaryOp(IntegerLiteral(15), "/", IntegerLiteral(3))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "5"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_048():
    """Test float literals and operations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", FloatType(), FloatLiteral(3.14)),
                    VarDecl("y", FloatType(), FloatLiteral(2.0)),
                    VarDecl("result", FloatType(), BinaryOp(Identifier("x"), "+", Identifier("y"))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "5.1400003"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_049():
    """Test constant declarations"""
    ast = Program(
        [
            ConstDecl("PI", FloatType(), FloatLiteral(3.14159))
        ],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("radius", FloatType(), FloatLiteral(2.0)),
                    VarDecl("area", FloatType(), 
                        BinaryOp(Identifier("PI"), "*", 
                                BinaryOp(Identifier("radius"), "*", Identifier("radius")))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("area"))]))
                ],
            )
        ],
    )
    expected = "12.5664"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_050():
    """Test multiple constant declarations"""
    ast = Program(
        [
            ConstDecl("MAX_SIZE", IntType(), IntegerLiteral(100)),
            ConstDecl("MIN_SIZE", IntType(), IntegerLiteral(1))
        ],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("size", IntType(), 
                        BinaryOp(Identifier("MAX_SIZE"), "+", Identifier("MIN_SIZE"))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("size"))]))
                ],
            )
        ],
    )
    expected = "101"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_051():
    """Test array assignment"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    Assignment(ArrayAccess(Identifier("arr"), IntegerLiteral(1)), IntegerLiteral(99)),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("arr"), IntegerLiteral(1)))]))
                ],
            )
        ],
    )
    expected = "99"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_052():
    """Test recursive function"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("factorial"), [IntegerLiteral(5)]))]))
                ],
            ),
            FuncDecl(
                "factorial",
                [Param("n", IntType())],
                IntType(),
                [
                    IfStmt(
                        BinaryOp(Identifier("n"), "<=", IntegerLiteral(1)),
                        BlockStmt([ReturnStmt(IntegerLiteral(1))]),
                        [],
                        BlockStmt([ReturnStmt(BinaryOp(Identifier("n"), "*", FunctionCall(Identifier("factorial"), [BinaryOp(Identifier("n"), "-", IntegerLiteral(1))])))])
                    )
                ],
            )
        ],
    )
    expected = "120"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_053():
    """Test nested if statements"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(10)),
                    IfStmt(
                        BinaryOp(Identifier("x"), ">", IntegerLiteral(5)),
                        BlockStmt([
                            IfStmt(
                                BinaryOp(Identifier("x"), ">", IntegerLiteral(8)),
                                BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("very big")]))]),
                                [],
                                BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("big")]))])
                            )
                        ]),
                        [],
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("small")]))])
                    )
                ],
            )
        ],
    )
    expected = "very big"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_054():
    """Test multiple array declarations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("nums", ArrayType(IntType(), 2), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)])),
                    VarDecl("flags", ArrayType(BoolType(), 2), ArrayLiteral([BooleanLiteral(True), BooleanLiteral(False)])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("nums"), IntegerLiteral(0))), "+", ArrayAccess(Identifier("flags"), IntegerLiteral(0)))])),
                ],
            )
        ],
    )
    expected = "1true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_055():
    """Test break statement in while loop"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("i", IntType(), IntegerLiteral(0)),
                    WhileStmt(
                        BooleanLiteral(True),
                        BlockStmt([
                            ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("i"))])),
                            Assignment(Identifier("i"), BinaryOp(Identifier("i"), "+", IntegerLiteral(1))),
                            IfStmt(
                                BinaryOp(Identifier("i"), ">=", IntegerLiteral(3)),
                                BlockStmt([BreakStmt()]),
                                [],
                                None
                            )
                        ])
                    )
                ],
            )
        ],
    )
    expected = "0\n1\n2"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_056():
    """Test continue statement in for loop"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 5), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3), IntegerLiteral(4), IntegerLiteral(5)])),
                    ForStmt(
                        "x",
                        Identifier("arr"),
                        BlockStmt([
                            IfStmt(
                                BinaryOp(BinaryOp(Identifier("x"), "%", IntegerLiteral(2)), "==", IntegerLiteral(0)),
                                BlockStmt([ContinueStmt()]),
                                [],
                                None
                            ),
                            ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("x"))]))
                        ])
                    )
                ],
            )
        ],
    )
    expected = "1\n3\n5"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_057():
    """Test function with multiple parameters"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("sum_three"), [IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)]))]))
                ],
            ),
            FuncDecl(
                "sum_three",
                [Param("a", IntType()), Param("b", IntType()), Param("c", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(BinaryOp(Identifier("a"), "+", Identifier("b")), "+", Identifier("c")))
                ],
            )
        ],
    )
    expected = "6"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_058():
    """Test string concatenation with multiple variables"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("first", StringType(), StringLiteral("Hello")),
                    VarDecl("second", StringType(), StringLiteral("World")),
                    VarDecl("result", StringType(), BinaryOp(BinaryOp(Identifier("first"), "+", StringLiteral(" ")), "+", Identifier("second"))),
                    ExprStmt(FunctionCall(Identifier("print"), [Identifier("result")]))
                ],
            )
        ],
    )
    expected = "Hello World"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_059():
    """Test array of floats"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("floats", ArrayType(FloatType(), 2), ArrayLiteral([FloatLiteral(1.5), FloatLiteral(2.5)])),
                    VarDecl("sum", FloatType(), BinaryOp(ArrayAccess(Identifier("floats"), IntegerLiteral(0)), "+", ArrayAccess(Identifier("floats"), IntegerLiteral(1)))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("sum"))]))
                ],
            )
        ],
    )
    expected = "4.0"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_060():
    """Test complex boolean expression"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", BoolType(), BooleanLiteral(True)),
                    VarDecl("b", BoolType(), BooleanLiteral(False)),
                    VarDecl("c", BoolType(), BooleanLiteral(True)),
                    VarDecl("result", BoolType(), BinaryOp(BinaryOp(Identifier("a"), "&&", Identifier("b")), "||", Identifier("c"))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_061():
    """Test empty array"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 0), ArrayLiteral([])),
                    ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("empty array created")]))
                ],
            )
        ],
    )
    expected = "empty array created"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_062():
    """Test variable shadowing"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(1)),
                    BlockStmt([
                        VarDecl("x", IntType(), IntegerLiteral(2)),
                        ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral("inner: "), "+", Identifier("x"))]))
                    ]),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral("outer: "), "+", Identifier("x"))]))
                ],
            )
        ],
    )
    expected = "inner: 2\nouter: 1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_063():
    """Test function returning array"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", ArrayType(IntType(), 2), FunctionCall(Identifier("create_array"), [])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("result"), IntegerLiteral(0)))]))
                ],
            ),
            FuncDecl(
                "create_array",
                [],
                ArrayType(IntType(), 2),
                [
                    ReturnStmt(ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20)]))
                ],
            )
        ],
    )
    expected = "10"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_064():
    """Test array passed to function"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("numbers", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("sum_array"), [Identifier("numbers")]))]))
                ],
            ),
            FuncDecl(
                "sum_array",
                [Param("arr", ArrayType(IntType(), 3))],
                IntType(),
                [
                    ReturnStmt(BinaryOp(BinaryOp(ArrayAccess(Identifier("arr"), IntegerLiteral(0)), "+", ArrayAccess(Identifier("arr"), IntegerLiteral(1))), "+", ArrayAccess(Identifier("arr"), IntegerLiteral(2))))
                ],
            )
        ],
    )
    expected = "6"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_065():
    """Test mixed arithmetic and logical operations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(5)),
                    VarDecl("y", IntType(), IntegerLiteral(10)),
                    VarDecl("result", BoolType(), BinaryOp(BinaryOp(Identifier("x"), "+", Identifier("y")), ">", IntegerLiteral(12))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_066():
    """Test nested while loops"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("i", IntType(), IntegerLiteral(0)),
                    WhileStmt(
                        BinaryOp(Identifier("i"), "<", IntegerLiteral(2)),
                        BlockStmt([
                            VarDecl("j", IntType(), IntegerLiteral(0)),
                            WhileStmt(
                                BinaryOp(Identifier("j"), "<", IntegerLiteral(2)),
                                BlockStmt([
                                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(BinaryOp(BinaryOp(StringLiteral(""), "+", Identifier("i")), "+", StringLiteral(",")), "+", Identifier("j"))])),
                                    Assignment(Identifier("j"), BinaryOp(Identifier("j"), "+", IntegerLiteral(1)))
                                ])
                            ),
                            Assignment(Identifier("i"), BinaryOp(Identifier("i"), "+", IntegerLiteral(1)))
                        ])
                    )
                ],
            )
        ],
    )
    expected = "0,0\n0,1\n1,0\n1,1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_067():
    """Test function with no parameters returning void"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("greet"), []))
                ],
            ),
            FuncDecl(
                "greet",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("Hello from function!")]))
                ],
            )
        ],
    )
    expected = "Hello from function!"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_068():
    """Test assignment to boolean variable"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("flag", BoolType(), BooleanLiteral(False)),
                    Assignment(Identifier("flag"), BooleanLiteral(True)),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("flag"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_069():
    """Test string comparison"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("s1", StringType(), StringLiteral("hello")),
                    VarDecl("s2", StringType(), StringLiteral("hello")),
                    VarDecl("result", BoolType(), BinaryOp(Identifier("s1"), "==", Identifier("s2"))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_070():
    """Test multiple return statements"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("check_number"), [IntegerLiteral(0)]))]))
                ],
            ),
            FuncDecl(
                "check_number",
                [Param("n", IntType())],
                IntType(),
                [
                    IfStmt(
                        BinaryOp(Identifier("n"), ">", IntegerLiteral(0)),
                        BlockStmt([ReturnStmt(IntegerLiteral(1))]),
                        [],
                        None
                    ),
                    IfStmt(
                        BinaryOp(Identifier("n"), "<", IntegerLiteral(0)),
                        BlockStmt([ReturnStmt(IntegerLiteral(-1))]),
                        [],
                        None
                    ),
                    ReturnStmt(IntegerLiteral(0))
                ],
            )
        ],
    )
    expected = "0"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_071():
    """Test array modification in function"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    ExprStmt(FunctionCall(Identifier("modify_array"), [Identifier("arr")])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("arr"), IntegerLiteral(0)))]))
                ],
            ),
            FuncDecl(
                "modify_array",
                [Param("a", ArrayType(IntType(), 3))],
                VoidType(),
                [
                    Assignment(ArrayAccess(Identifier("a"), IntegerLiteral(0)), IntegerLiteral(99))
                ],
            )
        ],
    )
    expected = "99"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_072():
    """Test early return in function"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("early_return"), [IntegerLiteral(5)]))]))
                ],
            ),
            FuncDecl(
                "early_return",
                [Param("x", IntType())],
                IntType(),
                [
                    IfStmt(
                        BinaryOp(Identifier("x"), ">", IntegerLiteral(3)),
                        BlockStmt([ReturnStmt(IntegerLiteral(100))]),
                        [],
                        None
                    ),
                    ReturnStmt(IntegerLiteral(0))
                ],
            )
        ],
    )
    expected = "100"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_073():
    """Test float array variable assignment with cloning"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", ArrayType(FloatType(), 2), ArrayLiteral([FloatLiteral(10.0), FloatLiteral(20.0)])),
                    VarDecl("b", ArrayType(FloatType(), 2), ArrayLiteral([FloatLiteral(10.0), FloatLiteral(20.0)])),
                    Assignment(Identifier("b"), Identifier("a")),
                    Assignment(ArrayAccessLValue(Identifier("b"), IntegerLiteral(1)), FloatLiteral(2.0)),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(
                                Identifier("float2str"), 
                                [ArrayAccess(Identifier("b"), IntegerLiteral(1))]
                            )]
                        )
                    ),
                    ExprStmt(
                        FunctionCall(
                            Identifier("print"), 
                            [FunctionCall(
                                Identifier("float2str"), 
                                [ArrayAccess(Identifier("a"), IntegerLiteral(1))]
                            )]
                        )
                    )
                ],
            )
        ],
    )
    expected = "2.0\n20.0"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_074():
    """Test boolean array with mixed values"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("flags", ArrayType(BoolType(), 4), ArrayLiteral([BooleanLiteral(True), BooleanLiteral(False), BooleanLiteral(True), BooleanLiteral(False)])),
                    ForStmt(
                        "flag",
                        Identifier("flags"),
                        IfStmt(
                            Identifier("flag"),
                            BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("yes")]))]),
                            [],
                            BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("no")]))])
                        )
                    )
                ],
            )
        ],
    )
    expected = "yes\nno\nyes\nno"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_075():
    """Test complex conditional expression"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(5)),
                    VarDecl("b", IntType(), IntegerLiteral(10)),
                    VarDecl("c", IntType(), IntegerLiteral(15)),
                    IfStmt(
                        BinaryOp(BinaryOp(Identifier("a"), "<", Identifier("b")), "&&", BinaryOp(Identifier("b"), "<", Identifier("c"))),
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("ascending")]))]),
                        [],
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("not ascending")]))])
                    )
                ],
            )
        ],
    )
    expected = "ascending"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_076():
    """Test function with float return type"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("average"), [IntegerLiteral(10), IntegerLiteral(20)]))]))
                ],
            ),
            FuncDecl(
                "average",
                [Param("a", IntType()), Param("b", IntType())],
                FloatType(),
                [
                    ReturnStmt(BinaryOp(BinaryOp(Identifier("a"), "+", Identifier("b")), "/", FloatLiteral(2.0)))
                ],
            )
        ],
    )
    expected = "15.0"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_077():
    """Test variable declaration with no initial value"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), None),
                    Assignment(Identifier("x"), IntegerLiteral(42)),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("x"))]))
                ],
            )
        ],
    )
    expected = "42"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_078():
    """Test string concatenation in loop"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", StringType(), StringLiteral("")),
                    VarDecl("nums", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    ForStmt(
                        "n",
                        Identifier("nums"),
                        Assignment(Identifier("result"), BinaryOp(Identifier("result"), "+", Identifier("n")))
                    ),
                    ExprStmt(FunctionCall(Identifier("print"), [Identifier("result")]))
                ],
            )
        ],
    )
    expected = "123"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_079():
    """Test complex array indexing"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 5), ArrayLiteral([IntegerLiteral(10), IntegerLiteral(20), IntegerLiteral(30), IntegerLiteral(40), IntegerLiteral(50)])),
                    VarDecl("index", IntType(), IntegerLiteral(2)),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("arr"), BinaryOp(Identifier("index"), "+", IntegerLiteral(1))))]))
                ],
            )
        ],
    )
    expected = "40"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_080():
    """Test function overloading simulation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("process_int"), [IntegerLiteral(5)]))]))
                ],
            ),
            FuncDecl(
                "process_int",
                [Param("value", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(Identifier("value"), "*", IntegerLiteral(2)))
                ],
            )
        ],
    )
    expected = "10"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_081():
    """Test array bounds edge case"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 1), ArrayLiteral([IntegerLiteral(99)])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("arr"), IntegerLiteral(0)))]))
                ],
            )
        ],
    )
    expected = "99"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_082():
    """Test mixed type operations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("i", IntType(), IntegerLiteral(5)),
                    VarDecl("f", FloatType(), FloatLiteral(2.5)),
                    VarDecl("result", FloatType(), BinaryOp(Identifier("i"), "*", Identifier("f"))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "12.5"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_083():
    """Test function with boolean parameter"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("bool_to_int"), [BooleanLiteral(True)]))]))
                ],
            ),
            FuncDecl(
                "bool_to_int",
                [Param("b", BoolType())],
                IntType(),
                [
                    IfStmt(
                        Identifier("b"),
                        BlockStmt([ReturnStmt(IntegerLiteral(1))]),
                        [],
                        BlockStmt([ReturnStmt(IntegerLiteral(0))])
                    )
                ],
            )
        ],
    )
    expected = "1"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_084():
    """Test complex return expression"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("complex_calc"), [IntegerLiteral(3), IntegerLiteral(4)]))]))
                ],
            ),
            FuncDecl(
                "complex_calc",
                [Param("a", IntType()), Param("b", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(BinaryOp(Identifier("a"), "*", Identifier("a")), "+", BinaryOp(Identifier("b"), "*", Identifier("b"))))
                ],
            )
        ],
    )
    expected = "25"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_085():
    """Test array of strings"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("words", ArrayType(StringType(), 3), ArrayLiteral([StringLiteral("one"), StringLiteral("two"), StringLiteral("three")])),
                    ExprStmt(FunctionCall(Identifier("print"), [ArrayAccess(Identifier("words"), IntegerLiteral(1))]))
                ],
            )
        ],
    )
    expected = "two"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_086():
    """Test while with complex condition"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(0)),
                    VarDecl("sum", IntType(), IntegerLiteral(0)),
                    WhileStmt(
                        BinaryOp(BinaryOp(Identifier("x"), "<", IntegerLiteral(5)), "&&", BinaryOp(Identifier("sum"), "<", IntegerLiteral(10))),
                        BlockStmt([
                            Assignment(Identifier("sum"), BinaryOp(Identifier("sum"), "+", Identifier("x"))),
                            Assignment(Identifier("x"), BinaryOp(Identifier("x"), "+", IntegerLiteral(1)))
                        ])
                    ),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("sum"))]))
                ],
            )
        ],
    )
    expected = "10"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_087():
    """Test assignment with array access"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    VarDecl("val", IntType(), ArrayAccess(Identifier("arr"), IntegerLiteral(2))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("val"))]))
                ],
            )
        ],
    )
    expected = "3"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_088():
    """Test function with array and scalar parameters"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("numbers", ArrayType(IntType(), 2), ArrayLiteral([IntegerLiteral(5), IntegerLiteral(10)])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("multiply_and_add"), [Identifier("numbers"), IntegerLiteral(3)]))]))
                ],
            ),
            FuncDecl(
                "multiply_and_add",
                [Param("arr", ArrayType(IntType(), 2)), Param("multiplier", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(BinaryOp(ArrayAccess(Identifier("arr"), IntegerLiteral(0)), "*", Identifier("multiplier")), "+", ArrayAccess(Identifier("arr"), IntegerLiteral(1))))
                ],
            )
        ],
    )
    expected = "25"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_089():
    """Test constant with boolean type"""
    ast = Program(
        [
            ConstDecl("DEBUG", BoolType(), BooleanLiteral(True))
        ],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    IfStmt(
                        Identifier("DEBUG"),
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("debug mode")]))]),
                        [],
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("release mode")]))])
                    )
                ],
            )
        ],
    )
    expected = "debug mode"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_090():
    """Test nested function with local variables"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("outer"), [IntegerLiteral(5)]))]))
                ],
            ),
            FuncDecl(
                "outer",
                [Param("x", IntType())],
                IntType(),
                [
                    VarDecl("local", IntType(), IntegerLiteral(10)),
                    ReturnStmt(FunctionCall(Identifier("inner"), [Identifier("x"), Identifier("local")]))
                ],
            ),
            FuncDecl(
                "inner",
                [Param("a", IntType()), Param("b", IntType())],
                IntType(),
                [
                    ReturnStmt(BinaryOp(Identifier("a"), "*", Identifier("b")))
                ],
            )
        ],
    )
    expected = "50"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_091():
    """Test large array"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("big", ArrayType(IntType(), 10), ArrayLiteral([
                        IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3), IntegerLiteral(4), IntegerLiteral(5),
                        IntegerLiteral(6), IntegerLiteral(7), IntegerLiteral(8), IntegerLiteral(9), IntegerLiteral(10)
                    ])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", ArrayAccess(Identifier("big"), IntegerLiteral(9)))]))
                ],
            )
        ],
    )
    expected = "10"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_092():
    """Test function returning boolean"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("is_even"), [IntegerLiteral(4)]))]))
                ],
            ),
            FuncDecl(
                "is_even",
                [Param("n", IntType())],
                BoolType(),
                [
                    ReturnStmt(BinaryOp(BinaryOp(Identifier("n"), "%", IntegerLiteral(2)), "==", IntegerLiteral(0)))
                ],
            )
        ],
    )
    expected = "true"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_093():
    """Test complex expression evaluation"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("result", IntType(), 
                        BinaryOp(
                            BinaryOp(IntegerLiteral(2), "*", BinaryOp(IntegerLiteral(3), "+", IntegerLiteral(4))),
                            "-",
                            BinaryOp(IntegerLiteral(1), "*", IntegerLiteral(5))
                        )),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("result"))]))
                ],
            )
        ],
    )
    expected = "9"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_094():
    """Test string array with for loop"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("names", ArrayType(StringType(), 3), ArrayLiteral([StringLiteral("Alice"), StringLiteral("Bob"), StringLiteral("Charlie")])),
                    ForStmt(
                        "name",
                        Identifier("names"),
                        ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral("Hello "), "+", Identifier("name"))]))
                    )
                ],
            )
        ],
    )
    expected = "Hello Alice\nHello Bob\nHello Charlie"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_095():
    """Test multiple variable assignments"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("a", IntType(), IntegerLiteral(1)),
                    VarDecl("b", IntType(), IntegerLiteral(2)),
                    VarDecl("c", IntType(), IntegerLiteral(3)),
                    Assignment(Identifier("a"), Identifier("b")),
                    Assignment(Identifier("b"), Identifier("c")),
                    Assignment(Identifier("c"), IntegerLiteral(10)),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(BinaryOp(BinaryOp(StringLiteral(""), "+", Identifier("a")), "+", Identifier("b")), "+", Identifier("c"))]))
                ],
            )
        ],
    )
    expected = "2310"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_096():
    """Test float array operations"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("prices", ArrayType(FloatType(), 3), ArrayLiteral([FloatLiteral(1.99), FloatLiteral(2.99), FloatLiteral(3.99)])),
                    VarDecl("total", FloatType(), BinaryOp(BinaryOp(ArrayAccess(Identifier("prices"), IntegerLiteral(0)), "+", ArrayAccess(Identifier("prices"), IntegerLiteral(1))), "+", ArrayAccess(Identifier("prices"), IntegerLiteral(2)))),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("total"))]))
                ],
            )
        ],
    )
    expected = "8.97"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_097():
    """Test conditional with function call"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("x", IntType(), IntegerLiteral(7)),
                    IfStmt(
                        FunctionCall(Identifier("is_positive"), [Identifier("x")]),
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("positive number")]))]),
                        [],
                        BlockStmt([ExprStmt(FunctionCall(Identifier("print"), [StringLiteral("not positive")]))])
                    )
                ],
            ),
            FuncDecl(
                "is_positive",
                [Param("num", IntType())],
                BoolType(),
                [
                    ReturnStmt(BinaryOp(Identifier("num"), ">", IntegerLiteral(0)))
                ],
            )
        ],
    )
    expected = "positive number"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_098():
    """Test array element modification in loop"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("nums", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    Assignment(ArrayAccess(Identifier("nums"), IntegerLiteral(0)), IntegerLiteral(10)),
                    Assignment(ArrayAccess(Identifier("nums"), IntegerLiteral(1)), IntegerLiteral(20)),
                    Assignment(ArrayAccess(Identifier("nums"), IntegerLiteral(2)), IntegerLiteral(30)),
                    ForStmt(
                        "n",
                        Identifier("nums"),
                        ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", Identifier("n"))]))
                    )
                ],
            )
        ],
    )
    expected = "10\n20\n30"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_099():
    """Test function with mixed parameter types"""
    ast = Program(
        [],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("arr", ArrayType(IntType(), 2), ArrayLiteral([IntegerLiteral(5), IntegerLiteral(15)])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(StringLiteral(""), "+", FunctionCall(Identifier("mixed_params"), [Identifier("arr"), FloatLiteral(2.5), BooleanLiteral(True)]))]))
                ],
            ),
            FuncDecl(
                "mixed_params",
                [Param("numbers", ArrayType(IntType(), 2)), Param("factor", FloatType()), Param("flag", BoolType())],
                FloatType(),
                [
                    IfStmt(
                        Identifier("flag"),
                        BlockStmt([ReturnStmt(BinaryOp(ArrayAccess(Identifier("numbers"), IntegerLiteral(0)), "*", Identifier("factor")))]),
                        [],
                        BlockStmt([ReturnStmt(BinaryOp(ArrayAccess(Identifier("numbers"), IntegerLiteral(1)), "*", Identifier("factor")))])
                    )
                ],
            )
        ],
    )
    expected = "12.5"
    assert CodeGenerator().generate_and_run(ast) == expected


def test_100():
    """Test comprehensive final test with all features"""
    ast = Program(
        [
            ConstDecl("VERSION", IntType(), IntegerLiteral(100))
        ],
        [
            FuncDecl(
                "main",
                [],
                VoidType(),
                [
                    VarDecl("data", ArrayType(IntType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])),
                    VarDecl("result", IntType(), FunctionCall(Identifier("process"), [Identifier("data")])),
                    ExprStmt(FunctionCall(Identifier("print"), [BinaryOp(BinaryOp(BinaryOp(StringLiteral("Test "), "+", Identifier("VERSION")), "+", StringLiteral(": ")), "+", Identifier("result"))]))
                ],
            ),
            FuncDecl(
                "process",
                [Param("arr", ArrayType(IntType(), 3))],
                IntType(),
                [
                    VarDecl("sum", IntType(), IntegerLiteral(0)),
                    ForStmt(
                        "item",
                        Identifier("arr"),
                        Assignment(Identifier("sum"), BinaryOp(Identifier("sum"), "+", Identifier("item")))
                    ),
                    ReturnStmt(BinaryOp(Identifier("sum"), "*", Identifier("VERSION")))
                ],
            )
        ],
    )
    expected = "Test 100: 600"
    assert CodeGenerator().generate_and_run(ast) == expected
