from utils import Checker


def test_001():
    """Test a valid program that should pass all checks"""
    source = """
const PI: float = 3.14;
func main() -> void {
    let x: int = 5;
    let y = x + 1;
}
"""
    expected = "Static checking passed"
    # Just check that it doesn't return an error
    assert Checker(source).check_from_source() == expected


def test_002():
    """Test redeclared variable error"""
    source = """
func main() -> void {
    let x: int = 5;
    let x: int = 10;
}
"""
    expected = "Redeclared Variable: x"
    assert Checker(source).check_from_source() == expected


def test_003():
    """Test undeclared identifier error"""
    source = """
func main() -> void {
    let x = y + 1;
}
"""
    expected = "Undeclared Identifier: y"
    assert Checker(source).check_from_source() == expected


def test_004():
    """Test type mismatch error"""
    source = """
func main() -> void {
    let x: int = "hello";
}
"""
    expected = "Type Mismatch In Statement: VarDecl(x, int, StringLiteral('hello'))"
    assert Checker(source).check_from_source() == expected


def test_005():
    """Test no main function error"""
    source = """
func hello() -> void {
    let x: int = 5;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_006():
    """Test break not in loop error"""
    source = """
func main() -> void {
    break;
}
"""
    expected = "Must In Loop: BreakStmt()"
    assert Checker(source).check_from_source() == expected


def test_007():
    """Test continue statement not in loop"""
    source = """
func main() -> void {
    continue;
}
"""
    expected = "Must In Loop: ContinueStmt()"
    assert Checker(source).check_from_source() == expected


def test_008():
    """Test invalid main function with non-void return type"""
    source = """
func main() -> int {
    return 1;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_009():
    """Test invalid main function with parameters"""
    source = """
func main(args: [string; 1]) -> void {
    print("Hello");
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_010():
    """Test redeclared constant"""
    source = """
const x: int = 5;
const x: int = 10;
func main() -> void {}
"""
    expected = "Redeclared Constant: x"
    assert Checker(source).check_from_source() == expected


def test_011():
    """Test redeclared function"""
    source = """
func foo() -> void {}
func foo() -> void {}
func main() -> void {}
"""
    expected = "Redeclared Function: foo"
    assert Checker(source).check_from_source() == expected


def test_012():
    """Test assigning to constant"""
    source = """
const PI = 3.14;
func main() -> void {
    PI = 3.14159;
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(PI), FloatLiteral(3.14159))"
    assert Checker(source).check_from_source() == expected


def test_013():
    """Test valid nested blocks and shadowing"""
    source = """
func main() -> void {
    let x = 10;
    {
        let x = 20;  // Shadows outer x
        print(int2str(x));  // Should print 20
    }
    print(int2str(x));  // Should print 10
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_014():
    """Test type mismatch in binary operation"""
    source = """
func main() -> void {
    let x = "hello" - "world";
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(StringLiteral('hello'), -, StringLiteral('world'))"
    assert Checker(source).check_from_source() == expected


def test_015():
    """Test boolean operation type mismatch"""
    source = """
func main() -> void {
    let result = 5 && true;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(5), &&, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_016():
    """Test valid array declaration and access"""
    source = """
func main() -> void {
    let arr: [int; 3] = [1, 2, 3];
    let x = arr[0];
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_017():
    """Test array access with non-integer index"""
    source = """
func main() -> void {
    let arr: [int; 3] = [1, 2, 3];
    let x = arr[true];
}
"""
    expected = "Type Mismatch In Expression: ArrayAccess(Identifier(arr), BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_018():
    """Test assignment with incompatible types"""
    source = """
func main() -> void {
    let x: int = 5;
    x = true;
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(x), BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_019():
    """Test return type mismatch"""
    source = """
func getNumber() -> int {
    return "not a number";
}
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: ReturnStmt(StringLiteral('not a number'))"
    assert Checker(source).check_from_source() == expected


def test_020():
    """Test return value in void function"""
    source = """
func doSomething() -> void {
    return 42;
}
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: ReturnStmt(IntegerLiteral(42))"
    assert Checker(source).check_from_source() == expected


def test_021():
    """Test non-boolean condition in if statement"""
    source = """
func main() -> void {
    if (42) {
        print("Not a boolean condition");
    }
}
"""
    expected = "Type Mismatch In Statement: IfStmt(condition=IntegerLiteral(42), then_stmt=BlockStmt([ExprStmt(FunctionCall(Identifier(print), [StringLiteral('Not a boolean condition')]))]))"
    assert Checker(source).check_from_source() == expected


def test_022():
    """Test non-boolean condition in while statement"""
    source = """
func main() -> void {
    while ("not a condition") {
        print("This is wrong");
    }
}
"""
    expected = "Type Mismatch In Statement: WhileStmt(StringLiteral('not a condition'), BlockStmt([ExprStmt(FunctionCall(Identifier(print), [StringLiteral('This is wrong')]))]))"
    assert Checker(source).check_from_source() == expected


def test_023():
    """Test function call with wrong number of arguments"""
    source = """
func add(a: int, b: int) -> int {
    return a + b;
}
func main() -> void {
    let result = add(1, 2, 3);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(add), [IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])"
    assert Checker(source).check_from_source() == expected


def test_024():
    """Test function call with wrong argument types"""
    source = """
func greet(name: string) -> void {
    print("Hello " + name);
}
func main() -> void {
    greet(42);
}
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(greet), [IntegerLiteral(42)]))"
    assert Checker(source).check_from_source() == expected


def test_025():
    """Test array type mismatch in declaration"""
    source = """
func main() -> void {
    let arr: [int; 3] = [true, false, true];
}
"""
    expected = "Type Mismatch In Statement: VarDecl(arr, [int; 3], ArrayLiteral([BooleanLiteral(True), BooleanLiteral(False), BooleanLiteral(True)]))"
    assert Checker(source).check_from_source() == expected


def test_026():
    """Test array size mismatch in declaration"""
    source = """
func main() -> void {
    let arr: [int; 3] = [1, 2];
}
"""
    expected = "Type Mismatch In Statement: VarDecl(arr, [int; 3], ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)]))"
    assert Checker(source).check_from_source() == expected


def test_027():
    """Test valid use of multiple nested blocks"""
    source = """
func main() -> void {
    let x = 1;
    {
        let y = 2;
        {
            let z = 3;
            print(int2str(x + y + z));
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_028():
    """Test shadowing in nested blocks"""
    source = """
func main() -> void {
    let x = 1;
    {
        let x = 2;
        {
            let x = 3;
            print(int2str(x));  // Prints 3
        }
        print(int2str(x));  // Prints 2
    }
    print(int2str(x));  // Prints 1
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_029():
    """Test valid for loop over array"""
    source = """
func main() -> void {
    let numbers = [1, 2, 3, 4, 5];
    for (num in numbers) {
        print(int2str(num));
    }
    for (num in [1, 2, 3, 4, 5]) {
        print(int2str(num));
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_030():
    """Test for loop with non-array iterable"""
    source = """
        func multiply_matrices(a: [[int; 2]; 2], b: [[int; 2]; 2]) -> [[int; 2]; 2] {
            let result = [[0, 0], [0, 0]];

            for (i in [0, 1]) {
                for (j in [0, 1]) {
                    for (k in [0, 1]) {
                        result[i][j] = result[i][j] + a[i][k] * b[k][j];
                    }
                }
            }

            return result;
        }

        func main() -> void {
            // Test matrix multiplication
            let matrix_a = [[1, 2], [3, 4]];
            let matrix_b = [[5, 6], [7, 8]];

            let result = multiply_matrices(matrix_a, matrix_b);

            print(int2str(result[0][0]) + " " + int2str(result[0][1]));
            print(int2str(result[1][0]) + " " + int2str(result[1][1]));
        }
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_031():
    """Test valid break and continue in loops"""
    source = """
    const PI = 3.14;
    func main() -> void {
    let i = 2;
    let b = true;
    let s = "Hello";
    print(s);
    print(s+i);
    print(s+PI);
    print(s+b);
    }
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_032():
    """Test break and continue in nested loops"""
    source = """
func main() -> void {
    let i = 0;
    while (i < 5) {
        let j = 0;
        while (j < 5) {
            if (i == 2 && j == 2) {
                break;  // Breaks inner loop
            }
            j = j + 1;
        }
        i = i + 1;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_033():
    """Test using void function in expression context"""
    source = """
func doSomething() -> void {
    print("Doing something");
}
func main() -> void {
    let x = doSomething();  // Can't assign void to variable
}
"""
    expected = "Type Mismatch In Statement: VarDecl(x, FunctionCall(Identifier(doSomething), []))"
    assert Checker(source).check_from_source() == expected


def test_034():
    """Test valid multidimensional array access"""
    source = """
func main() -> void {
    let matrix: [[int; 2]; 2] = [[1, 2], [3, 4]];
    let element = matrix[0][1];  // Gets 2
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_035():
    """Test type mismatch in arithmetic expression"""
    source = """
func main() -> void {
    let result = 5 + true;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(5), +, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_036():
    """Test valid int-to-float promotion"""
    source = """
func main() -> void {
    let x: float = 5;  // Invalid: int promotes to float
}
"""
    expected = "Type Mismatch In Statement: VarDecl(x, float, IntegerLiteral(5))"
    assert Checker(source).check_from_source() == expected


def test_037():
    """Test invalid float-to-int implicit conversion"""
    source = """
func main() -> void {
    let x: int = 3.14;  // Invalid: float cannot implicitly convert to int
}
"""
    expected = "Type Mismatch In Statement: VarDecl(x, int, FloatLiteral(3.14))"
    assert Checker(source).check_from_source() == expected


def test_038():
    """Test valid string concatenation"""
    source = """
func main() -> void {
    let greeting = "Hello, " + "World!";
    print(greeting);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_039():
    """Test valid string with int concatenation using str function"""
    source = """
func main() -> void {
    let age = 25;
    let message = "Age: " + int2str(age);
    print(message);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_040():
    """Test invalid string operations"""
    source = """
func main() -> void {
    let result = "hello" - "h";  // Strings don't support subtraction
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(StringLiteral('hello'), -, StringLiteral('h'))"
    assert Checker(source).check_from_source() == expected


def test_041():
    """Test valid array element assignment"""
    source = """
func main() -> void {
    let numbers = [1, 2, 3];
    numbers[1] = 42;  // Valid assignment
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_042():
    """Test array element type mismatch in assignment"""
    source = """
func main() -> void {
    let numbers = [1, 2, 3];
    numbers[1] = true;  // Type mismatch
}
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(Identifier(numbers), IntegerLiteral(1)), BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_043():
    """Test valid function with multiple return statements"""
    source = """
func max(a: int, b: int) -> int {
    if (a > b) {
        return a;
    } else {
        return b;
    }
}
func main() -> void {
    let result = max(5, 10);
    print(int2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_044():
    """Test returning void when non-void is expected"""
    source = """
func getValue() -> int {
    // Missing return statement or wrong return type
}
func main() -> void {
    let x = getValue();
}
"""
    expected = "Type Mismatch In Statement: FuncDecl(getValue, [], int, [])"
    assert Checker(source).check_from_source() == expected


def test_045():
    """Test valid recursive function"""
    source = """
func factorial(n: int) -> int {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}
func main() -> void {
    let result = factorial(5);
    print(int2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_046():
    """Test modulo operator with non-integer operand"""
    source = """
func main() -> void {
    let result = 10 % 3.5;  // Modulo requires integer operands
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(10), %, FloatLiteral(3.5))"
    assert Checker(source).check_from_source() == expected


def test_047():
    """Test valid comparison operations"""
    source = """
func main() -> void {
    let a: bool = 5 < 10;
    let b: bool = 3.14 <= 3.14;
    let c: bool = 7 >= 2;
    let d: bool = 5.0 > 5;
    let e: bool = true == true;
    let f: bool = false != true;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_048():
    """Test valid logical operations"""
    source = """
func main() -> void {
    let a = true && false;
    let b = true || false;
    let c = !true;
    let d = !(5 < 10);
    let e = (5 > 3) && (10 != 20);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_049():
    """Test logical operations with non-boolean operands"""
    source = """
func main() -> void {
    let result = 5 || true;  // Logical OR requires boolean operands
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(5), ||, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_050():
    """Test valid unary operations"""
    source = """
func main() -> void {
    let a = -5;
    let b = -3.14;
    let c = !true;
    let d = -(1 + 2);
    let e = !(1 < 2);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_051():
    """Test unary operation type mismatch"""
    source = """
func main() -> void {
    let a = -true;  // Unary minus requires numeric operand
}
"""
    expected = "Type Mismatch In Expression: UnaryOp(-, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_052():
    """Test valid complex nested expressions"""
    source = """
func main() -> void {
    let a = (5 + 3) * (2 - 1) / 2;
    let b = ((true && false) || (5 > 3)) && !false;
    let c = -((5 + 3) * 2);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_053():
    """Test valid built-in function calls"""
    source = """
func main() -> void {
    let s = input();
    print("You entered: " + s);
    let num = str2int(s);
    let dec = str2float("3.14");
    let text = int2str(42);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_054():
    """Test built-in function with wrong argument type"""
    source = """
func main() -> void {
    let num = str2int(true);  // int() expects string argument
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(str2int), [BooleanLiteral(True)])"
    assert Checker(source).check_from_source() == expected


def test_055():
    """Test valid use of built-in print function"""
    source = """
func main() -> void {
    print("Hello, World!");
    let name = "Alice";
    print("Hello, " + name);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_056():
    """Test invalid use of print function"""
    source = """
func main() -> void {
    print(42);  // print expects string argument
}
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(print), [IntegerLiteral(42)]))"
    assert Checker(source).check_from_source() == expected


def test_057():
    """Test valid constant array declarations"""
    source = """
const PRIMES: [int; 5] = [2, 3, 5, 7, 11];
const EMPTY: [int; 0] = [];
func main() -> void {
    let x = PRIMES[2];  // Gets 5
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_058():
    """Test modifying constant array elements"""
    source = """
const NUMBERS: [int; 3] = [1, 2, 3];
func main() -> void {
    NUMBERS[1] = 42;  // Can't modify constant array elements
}
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(Identifier(NUMBERS), IntegerLiteral(1)), IntegerLiteral(42))"
    assert Checker(source).check_from_source() == expected


def test_059():
    source = """
    func swap(arr: [int; 5], i: int, j: int) -> void {
        let temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }
    
    func main() -> void {
        // Test array manipulation and passing arrays to functions
        let numbers = [5, 2, 9, 1, 7];
        
        // Bubble sort
        for (i in [0, 1, 2, 3]) {
            for (j in [0, 1, 2, 3]) {
                if (numbers[j] > numbers[j+1]) {
                    swap(numbers, j, j+1);
                }
            }
        }
        
        // Print sorted array
        for (num in numbers) {
            print(int2str(num));
        }
    }
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(Identifier(arr), Identifier(i)), ArrayAccess(Identifier(arr), Identifier(j)))"
    # only pass by value - immutable
    assert Checker(source).check_from_source() == expected


def test_060():
    """Test valid reassignment of mutable variables"""
    source = """
func main() -> void {
    let x = 5;
    x = 10;
    let s = "hello";
    s = "world";
    let arr = [1, 2, 3];
    arr = [4, 5, 6];
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_061():
    """Test valid type inference for variables"""
    source = """
func main() -> void {
    let i = 42;        // Inferred as int
    let f = 3.14;      // Inferred as float
    let b = true;      // Inferred as bool
    let s = "hello";   // Inferred as string
    let a = [1, 2, 3]; // Inferred as [int; 3]
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_062():
    """Test heterogeneous array elements"""
    source = """
func main() -> void {
    let mix = [1, true, "hello"];  // Elements must have same type
}
"""
    expected = "Type Mismatch In Expression: ArrayLiteral([IntegerLiteral(1), BooleanLiteral(True), StringLiteral('hello')])"
    assert Checker(source).check_from_source() == expected


def test_063():
    """Test valid empty array with type annotation"""
    source = """
func main() -> void {
    let empty: [int; 0] = [];
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_064():
    """Test empty array without type annotation"""
    source = """
func main() -> void {
    let empty = [];  // Type cannot be inferred
}
"""
    expected = "Type Cannot Be Inferred: VarDecl(empty, ArrayLiteral([]))"
    assert Checker(source).check_from_source() == expected


def test_065():
    """Test valid 2D array operations"""
    source = """
func main() -> void {
    let matrix: [[int; 2]; 2] = [[1, 2], [3, 4]];
    let element = matrix[0][1];
    let row = matrix[1];
    row[0] = 42;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_066():
    """Test 2D array dimension mismatch"""
    source = """
func main() -> void {
    let matrix: [[int; 2]; 3] = [[1, 2], [3, 4]];  // Need 3 rows, only provided 2
}
"""
    expected = "Type Mismatch In Statement: VarDecl(matrix, [[int; 2]; 3], ArrayLiteral([ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)]), ArrayLiteral([IntegerLiteral(3), IntegerLiteral(4)])]))"
    assert Checker(source).check_from_source() == expected


def test_067():
    """Test valid type promotion in mixed arithmetic"""
    source = """
func main() -> void {
    let a: float = 3.14 + 2;    // int promotes to float
    let b: float = 5 / 2.0;     // int promotes to float
    let c: float = 7 - 3.5;     // int promotes to float
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_068():
    """Test array and scalar type mismatch"""
    source = """
func increase(a: int) -> void {
a = a + 1;  // Raise error since param is constant
}

func main() -> void {
    increase(5);
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(a), BinaryOp(Identifier(a), +, IntegerLiteral(1)))"
    assert Checker(source).check_from_source() == expected


def test_069():
    """Test valid function returning array"""
    source = """
func getNumbers() -> [int; 3] {
    return [1, 2, 3];
}
func main() -> void {
    let arr = getNumbers();
    print(int2str(arr[0]));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_070():
    """Test function with array parameter"""
    source = """
func sum(numbers: [int; 3]) -> int {
    return numbers[0] + numbers[1] + numbers[2];
}
func main() -> void {
    let arr = [1, 2, 3];
    let total = sum(arr);
    print(int2str(total));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_071():
    """Test function with array parameter size mismatch"""
    source = """
func sum(numbers: [int; 3]) -> int {
    return numbers[0] + numbers[1] + numbers[2];
}
func main() -> void {
    let arr = [1, 2];
    let total = sum(arr);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(sum), [Identifier(arr)])"
    assert Checker(source).check_from_source() == expected


def test_072():
    """Test assignment type coercion"""
    source = """
func main() -> void {
    let f: float = 3.14;
    f = 42;  // Invalid: int promotes to float
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(f), IntegerLiteral(42))"
    assert Checker(source).check_from_source() == expected


def test_073():
    """Test string comparison operations"""
    source = """
func main() -> void {
    let a: bool = "apple" == "apple";
    let b: bool = "banana" != "apple";
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_074():
    """Test string and non-string comparison"""
    source = """
func main() -> void {
    let result = "hello" == 42;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(StringLiteral('hello'), ==, IntegerLiteral(42))"
    assert Checker(source).check_from_source() == expected


def test_075():
    """Test returning from non-void function without value"""
    source = """
func getValue() -> int {
    return;  // Missing return value
}
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: ReturnStmt()"
    assert Checker(source).check_from_source() == expected


def test_076():
    """Test array size consistency"""
    source = """
func main() -> void {
    let a: [int; 3] = [1, 2, 3];
    let b: [int; 3] = [4, 5, 6];
    a = b;  // Valid: same size and element type
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_077():
    """Test valid function call with multiple arguments"""
    source = """
func calculate(a: string, b: float, c: bool) -> float {
    if (c) {
        return str2float(a) + b;
    } else {
        return str2float(a) - b;
    }
}
func main() -> void {
    let result = calculate("10", 3.14, true);
    print(float2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_078():
    """Test modulo result in float context"""
    source = """
func main() -> void {
    let a: int = 10 % 3;   // Valid: result is int
    let b: float = 10 % 3; // Invalid: modulo result can't be assigned to float
}
"""
    expected = "Type Mismatch In Statement: VarDecl(b, float, BinaryOp(IntegerLiteral(10), %, IntegerLiteral(3)))"
    assert Checker(source).check_from_source() == expected


def test_079():
    """Test valid boolean operations in complex expressions"""
    source = """
func main() -> void {
    let a = true;
    let b = false;
    let c = (a && b) || (a && !b) || (!a && b);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_080():
    """Test accessing non-array with indexing operator"""
    source = """
func main() -> void {
    let x = 42;
    let y = x[0];  // x is not an array
}
"""
    expected = "Type Mismatch In Expression: ArrayAccess(Identifier(x), IntegerLiteral(0))"
    assert Checker(source).check_from_source() == expected


def test_081():
    """Test valid integer division"""
    source = """
func main() -> void {
    let a = 10 / 3;  // Result is 3 (integer division)
    let b = 10.0 / 3;  // Result is 3.333... (floating point division)
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_082():
    """Test multiple type errors in complex expression"""
    source = """
func main() -> void {
    let result = (5 + true) * ("hello" - 10);
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(5), +, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_083():
    """Test non-void function as statement"""
    source = """
func getValue() -> int {
    return 42;
}
func main() -> void {
    getValue();  // Result is discarded
}
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(getValue), []))"
    assert Checker(source).check_from_source() == expected


def test_084():
    """Test void function as statement"""
    source = """
func doSomething() -> void {
    print("Doing something");
}
func main() -> void {
    doSomething();  // Valid as statement
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_085():
    """Test complex nested if statements"""
    source = """
func main() -> void {
    let a = true;
    let b = false;
    
    if (a) {
        if (b) {
            print("a and b are true");
        } else {
            print("a is true, b is false");
        }
    } else {
        if (b) {
            print("a is false, b is true");
        } else {
            print("a and b are false");
        }
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_086():
    """Test valid array assignment with matching types"""
    source = """
func main() -> void {
    let a: [int; 3] = [1, 2, 3];
    let b: [int; 3] = [4, 5, 6];
    b = a;  // Valid: same size and type
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_087():
    """Test valid pipeline operator"""
    source = """
func double(x: int) -> int {
    return x * 2;
}
func isEven(x: int) -> bool {
    return x % 2 == 0;
}
func main() -> void {
    let result = 10 >> double >> isEven;
    print(bool2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_088():
    """Test pipeline with wrong input type"""
    source = """
func capitalize(s: string) -> string {
    return s;  // Simplified for testing
}
func main() -> void {
    let result = 42 >> capitalize;  // capitalize expects string
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(42), >>, Identifier(capitalize))"
    assert Checker(source).check_from_source() == expected


def test_089():
    """Test pipeline with function call"""
    source = """
func add(x: int, y: int) -> int {
    return x + y;
}
func main() -> void {
    let result = 10 >> add(5);  // 10 becomes first argument, 5 is second
    print(int2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_090():
    """Test pipeline with type mismatch in function call"""
    source = """
func concat(s1: string, s2: string) -> string {
    return s1 + s2;
}
func main() -> void {
    let result = "Hello" >> concat(42);  // concat expects string, not int
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(StringLiteral('Hello'), >>, FunctionCall(Identifier(concat), [IntegerLiteral(42)]))"
    assert Checker(source).check_from_source() == expected


def test_091():
    """Test valid nested array initialization"""
    source = """
func main() -> void {
    let matrix: [[int; 2]; 2] = [[1, 2], [3, 4]];
    let cube: [[[int; 2]; 2]; 2] = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]];
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_092():
    """Test complex array access in expressions"""
    source = """
func main() -> void {
    let matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
    let sum = matrix[0][0] + matrix[1][1] + matrix[2][2];  // Sum of diagonal
    print(int2str(sum));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_093():
    """Test const declaration with complex expression"""
    source = """
const PI = 3.14159;
const RADIUS = 10;
const AREA = PI * RADIUS * RADIUS;  // Computed from other constants
func main() -> void {
    print("Area: " + float2str(AREA));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_094():
    """Test const declaration with forward reference"""
    source = """
const B = A;  // Forward reference
const A = 42;
func main() -> void {}
"""
    expected = "Undeclared Identifier: A"
    assert Checker(source).check_from_source() == expected


def test_095():
    """Test function parameter shadowing global const"""
    source = """
const x = 10;
func test(x: int) -> int {
    return x * 2;  // Uses parameter x, not global x
}
func main() -> void {
    let result = test(5);  // Result is 10
    print(int2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_096():
    """Test multiple function parameters with the same name"""
    source = """
func badFunc(a: int, a: string) -> int {  // Parameter redeclaration
    return 0;
}
func main() -> void {}
"""
    expected = "Redeclared Parameter: a"
    assert Checker(source).check_from_source() == expected


def test_097():
    """Test valid different scopes with same names"""
    source = """
func foo() -> void {
    let x = 1;
}
func bar() -> void {
    let x = "hello";  // Valid: different function scope
}
func main() -> void {
    let x = true;     // Valid: different function scope
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_098():
    """Test correct logical operation precedence"""
    source = """
func main() -> void {
    let result = true && false || true;  // Should be (true && false) || true = true
    print(bool2str(result));
}

"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_099():
    """Test correct arithmetic operation precedence"""
    source = """
func main() -> void {
    let result = 2 + 3 * 4;  // Should be 2 + (3 * 4) = 14
    print(int2str(result));
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_100():
    """Test parameter is treated as constant (cannot reassign)"""
    source = """
func increment(x: int) -> int {
    x = x + 1;  // Error: cannot modify parameter
    return x;
}
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(x), BinaryOp(Identifier(x), +, IntegerLiteral(1)))"
    assert Checker(source).check_from_source() == expected
