from utils import Parser


def test_001():
    source = """func main() -> void {}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_002():
    source = """func add(a: int, b: int) -> int { return a + b; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_003():
    source = """func main() -> void { let x: int = 42; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_004():
    source = """func main() -> void { let name = "Alice"; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_005():
    source = """const PI: float = 3.14159; func main() -> void {}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_006():
    source = """func main() -> void { 
        if (x > 0) { 
            print("positive"); 
        } else { 
            print("negative"); 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_007():
    source = """func main() -> void { 
        let i = 0;
        while (i < 10) { 
            i = i + 1; 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_008():
    source = """func main() -> void { 
        let numbers = [1, 2, 3, 4, 5];
        for (num in numbers) { 
            print(str(num)); 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_009():
    source = """func main() -> void { 
        let arr: [int; 3] = [1, 2, 3];
        let first = arr[0];
        arr[1] = 42;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_010():
    source = """func main() -> void { 
        let result = data >> process >> validate >> transform;
        let calculation = 5 >> add(3) >> multiply(2);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_011():
    source = """func main() -> void { let x = 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 33: <EOF>"
    assert Parser(source).parse() == expected


def test_012():
    source = """func main() -> void { let x = 42 }"""
    expected = "Error on line 1 col 33: }"
    assert Parser(source).parse() == expected


def test_013():
    source = """func main() -> void { let arr: [int; 5] = [1, 2, 3, 4, 5]; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_014():
    source = """func main() -> void { let empty: [int; 0] = []; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_015():
    source = """func main() -> void { let matrix: [[int; 3]; 2] = [[1, 2, 3], [4, 5, 6]]; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_016():
    source = """func main() -> void { let text = "Hello\\nWorld\\t!"; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_017():
    source = """func main() -> void { let result = 2 + 3 * 4 - 1; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_018():
    source = """func main() -> void { let condition = true && false || !true; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_019():
    source = """func main() -> void { let check = (x >= 5) && (y < 10) && (z == 0); }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_020():
    source = """func main() -> void { let calc = (2 + 3) * (4 - 1); }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_021():
    source = """func main() -> void { let arr = [1, 2, 3]; let first = arr[0]; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_022():
    source = """func main() -> void { let arr = [1, 2, 3]; arr[1] = 42; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_023():
    source = """func main() -> void { let matrix = [[1, 2], [3, 4]]; let elem = matrix[0][1]; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_024():
    source = """func getValue() -> int { return 42; } func main() -> void { let x = getValue(); }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_025():
    source = """func add(a: int, b: int) -> int { return a + b; } func main() -> void { let sum = add(5, 3); }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_026():
    source = """func f(x: int) -> int { return x * 2; } func main() -> void { let result = f(f(5)); }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_027():
    source = """func main() -> void { if (x > 0) { print("positive"); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_028():
    source = """func main() -> void { if (x > 0) { print("positive"); } else { print("negative"); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_029():
    source = """func main() -> void { 
        if (score >= 90) { 
            grade = "A"; 
        } else if (score >= 80) { 
            grade = "B"; 
        } else { 
            grade = "C"; 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_030():
    source = """func main() -> void { 
        if (x > 0) { 
            if (y > 0) { 
                print("both positive"); 
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_031():
    source = """func main() -> void { 
        let i = 0;
        while (i < 10) { 
            i = i + 1; 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_032():
    source = """func main() -> void { 
        while ((x > 0) && (y < 100)) { 
            x = x - 1; 
            y = y + 2; 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_033():
    source = """func main() -> void { 
        let numbers = [1, 2, 3, 4, 5];
        for (num in numbers) { 
            print(str(num)); 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_034():
    source = """func main() -> void { 
        let names = ["Alice", "Bob", "Charlie"];
        for (name in names) { 
            print(name); 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_035():
    source = """func main() -> void { 
        for (i in [1, 2, 3]) {
            for (j in [4, 5, 6]) {
                print(str(i) + " " + str(j));
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_036():
    source = """func calculate() -> int { return 42 + 8; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_037():
    source = """func max(a: int, b: int) -> int { 
        if (a > b) { 
            return a; 
        } else { 
            return b; 
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_038():
    source = """func process() -> void { 
        print("processing"); 
        return; 
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_039():
    source = """const PI: float = 3.14159; func main() -> void { let area = PI * r * r; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_040():
    source = """
    const MAX_SIZE: int = 100;
    const PI: float = 3.14159;
    const APP_NAME: string = "HLang";
    func main() -> void {}
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_041():
    source = """func main() -> void { 
        let x = 42; 
        let y = 3.14; 
        let z = true; 
        let s = "hello"; 
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_042():
    source = """func main() -> void { let numbers = [1, 2, 3, 4, 5]; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_043():
    source = """func main() -> void { 
        let scientific = 1.23e10; 
        let negative_exp = 4.56E-3; 
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_044():
    source = """func main() -> void { 
        let neg = -42; 
        let pos = +3.14; 
        let not_flag = !true; 
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_045():
    source = """func main() -> void { 
        let result = data >> process;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_046():
    source = """func main() -> void { 
        let result = data >> filter >> map >> reduce;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_047():
    source = """func main() -> void { 
        let result = 5 >> add(3) >> multiply(2);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_048():
    source = """func main() -> void { 
        let complex = (a + b) * c >> process >> (d - e);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_049():
    source = """func processArray(arr: [int; 5]) -> int { 
        let sum = 0;
        for (x in arr) { 
            sum = sum + x; 
        }
        return sum;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_050():
    source = """func mixed(name: string, age: int, active: bool, scores: [float; 3]) -> void { 
        print(name); 
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_051():
    source = """func empty() -> void {}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_052():
    source = """func getValue() -> int { return 42; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_053():
    source = """func factorial(n: int) -> int { 
        if (n <= 1) { 
            return 1; 
        }
        return n * factorial(n - 1);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_054():
    source = """
    func isEven(n: int) -> bool { 
        if (n == 0) { return true; }
        return isOdd(n - 1);
    }
    func isOdd(n: int) -> bool { 
        if (n == 0) { return false; }
        return isEven(n - 1);
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_055():
    source = """func main() -> void { 
        let greeting = "Hello, " + name + "!"; 
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_056():
    source = """func main() -> void { 
        let equal = (str1 == str2);
        let less = (str1 < str2);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_057():
    source = """func main() -> void { 
        let t = true;
        let f = false;
        let and_result = t && f;
        let or_result = t || f;
        let not_result = !t;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_058():
    source = """func main() -> void { 
        if ((age >= 18 && hasLicense) || isEmergency) {
            allowDriving = true;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_059():
    source = """func main() -> void { 
        let arr = [1, 2, 3];
        arr[0] = arr[1] + arr[2];
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_060():
    source = """func main() -> void { 
        let matrix = [[1, 2], [3, 4]];
        matrix[0][1] = matrix[1][0] + 10;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_061():
    source = """func main() -> void { 
        let matrix: [[int; 2]; 2] = [[1 + 2, 3 * 4], [5 - 1, 6 / 2]];
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_062():
    source = """func getValue(x: int) -> int { return x * 2; }
    func main() -> void { 
        let arr = [getValue(1), getValue(2), getValue(3)];
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_063():
    source = """func main() -> void { 
        let arr = [10, 20, 30];
        let index = 1;
        let value = arr[index + 1];
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_064():
    source = """func process(x: int) -> int { return x + 1; }
    func main() -> void { 
        let result = process(arr[process(0)]);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_065():
    source = """func main() -> void { 
        let x: int = 10;
        let y: float = 3.14;
        let z: bool = true;
        let s: string = "hello";
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_066():
    source = """func main() -> void { 
        let x = 10;
        {
            let x = 20;
            print(str(x));
        }
        print(str(x));
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_067():
    source = """func main() -> void { 
        let i = 0;
        while (i < 10) {
            if (i == 5) {
                break;
            }
            if (i % 2 == 0) {
                continue;
            }
            print(str(i));
            i = i + 1;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_068():
    source = """func main() -> void { 
        let numbers = [1, 2, 3, 4, 5];
        for (num in numbers) {
            if (num == 3) {
                break;
            }
            if (num % 2 == 0) {
                continue;
            }
            print(str(num));
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_069():
    source = """func main() -> void { 
        let quotient = 17 / 5;
        let remainder = 17 % 5;
        let float_div = 17.0 / 5.0;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_070():
    source = """func main() -> void { 
        let result1 = 2 + 3 * 4;      // 14
        let result2 = (2 + 3) * 4;    // 20
        let result3 = 2 * 3 + 4;      // 10
        let result4 = 2 * (3 + 4);    // 14
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_071():
    source = """func main() -> void { 
        let x = 5;
        x = x + 3 * 2;    // x = 11
        x = (x + 3) * 2;  // x = 28
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_072():
    source = """func main() -> void { 
        let result = true && false || true;   // true (AND has higher precedence)
        let result2 = true && (false || true); // true  
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_073():
    source = """func main() -> void { 
        let check1 = 2 + 3 > 4;       // true (5 > 4)
        let check2 = 2 + 3 == 5;      // true
        let check3 = 2 * 3 <= 6;      // true
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_074():
    source = """func main() -> void { 
        let result = (2 + 3) >> multiply(4) >> subtract(5);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_075():
    source = """func main() -> void { 
        let complex = ((a + b) * (c - d)) / ((e >> f) + (g || h));
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_076():
    source = """func complex(a: [int; 10], b: string, c: bool) -> [float; 5] {
        let result: [float; 5] = [1.0, 2.0, 3.0, 4.0, 5.0];
        return result;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_077():
    source = """func printArray(arr: [int; 3]) -> void {
        for (x in arr) {
            print(str(x));
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_078():
    source = """func main() -> void { 
        let empty: [string; 0] = [];
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_079():
    source = """func main() -> void { 
        let mixed = (42 + 3.14) > (true && false);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_080():
    source = """func main() -> void { 
        let special = "Tab:\\tNewline:\\nQuote:\\"Hello\\"";
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_081():
    source = """func main() -> void { 
        let ints: [int; 3] = [1, 2, 3];
        let floats: [float; 3] = [1.1, 2.2, 3.3];
        let bools: [bool; 3] = [true, false, true];
        let strings: [string; 3] = ["a", "b", "c"];
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_082():
    source = """func double(x: int) -> int { return x * 2; }
    func main() -> void { 
        let result = double(5) + double(3) - double(1);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_083():
    source = """func process(x: int) -> int { return x + 10; }
    func main() -> void { 
        let arr = [1, 2, 3];
        let result = process(arr[1]);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_084():
    source = """func main() -> void { 
        let arr = [10, 20, 30];
        if (arr[0] > arr[1]) {
            print("First is larger");
        } else {
            print("Second is larger or equal");
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_085():
    source = """func main() -> void { 
        let arr = [1, 2, 3, 4, 5];
        for (i in [0, 1, 2, 3, 4]) {
            arr[i] = arr[i] * 2;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_086():
    source = """func getIndex() -> int { return 1; }
    func getValue(x: int) -> int { return x + 5; }
    func main() -> void { 
        let arr = [10, 20, 30];
        let result = getValue(arr[getIndex()]);
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_087():
    source = """func main() -> void { 
        let complex = (x > 0) && (y < 10) || (z == 5) && !flag;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_088():
    source = """func main() -> void { 
        if (x > 0) {
            y = x * 2;
            z = y + 1;
        } else {
            y = 0;
            z = -1;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_089():
    source = """func classify(score: int) -> string {
        if (score >= 90) {
            return "A";
        } else if (score >= 80) {
            return "B";
        } else if (score >= 70) {
            return "C";
        } else {
            return "F";
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_090():
    source = """func findValue(arr: [int; 5], target: int) -> int {
        for (i in [0, 1, 2, 3, 4]) {
            if (arr[i] == target) {
                return i;
            }
        }
        return -1;
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_091():
    source = """func () -> void {}"""
    expected = "Error on line 1 col 5: ("
    assert Parser(source).parse() == expected


def test_092():
    source = """func test(x) -> void {}"""
    expected = "Error on line 1 col 11: )"
    assert Parser(source).parse() == expected


def test_093():
    source = """func test() {}"""
    expected = "Error on line 1 col 12: {"
    assert Parser(source).parse() == expected


def test_094():
    source = """func main() -> void { let arr: [int; ] = []; }"""
    expected = "Error on line 1 col 37: ]"
    assert Parser(source).parse() == expected


def test_095():
    source = """func main() -> void { if { print("error"); } }"""
    expected = "Error on line 1 col 25: {"
    assert Parser(source).parse() == expected


def test_096():
    source = """func main() -> void { while { print("error"); } }"""
    expected = "Error on line 1 col 28: {"
    assert Parser(source).parse() == expected


def test_097():
    source = """func main() -> void { for (x) { print("error"); } }"""
    expected = "Error on line 1 col 28: )"
    assert Parser(source).parse() == expected


def test_098():
    source = """func main() -> void { let x = arr[]; }"""
    expected = "Error on line 1 col 34: ]"
    assert Parser(source).parse() == expected


def test_099():
    source = """func main() -> void { let x = (2 + 3; }"""
    expected = "Error on line 1 col 36: ;"
    assert Parser(source).parse() == expected


def test_100():
    source = """
    const MAX_SIZE: int = 100;
    const PI: float = 3.14159;
    
    func factorial(n: int) -> int {
        if (n <= 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }
    
    func processArray(arr: [int; 5]) -> [int; 5] {
        let result: [int; 5] = [0, 0, 0, 0, 0];
        for (i in [0, 1, 2, 3, 4]) {
            result[i] = arr[i] * 2;
        }
        return result;
    }
    
    func main() -> void {
        let numbers: [int; 5] = [1, 2, 3, 4, 5];
        let processed = processArray(numbers);
        
        for (num in processed) {
            if (num > 5) {
                print("Large: " + str(num));
            } else {
                print("Small: " + str(num));
            }
        }
        
        let fact = factorial(5);
        let area = PI * 10.0 * 10.0;
        let complex = (fact + 10) >> process >> validate;
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected
