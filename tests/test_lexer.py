from utils import Tokenizer


def test_001():
    source = "abc"
    expected = "abc,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_002():
    source = "func main if else while for let const"
    expected = "func,main,if,else,while,for,let,const,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_003():
    source = "42 0 -17 007"
    expected = "42,0,-,17,007,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_004():
    source = "3.14 -2.5 0.0 42. 5."
    expected = "3.14,-,2.5,0.0,42.,5.,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_005():
    source = "true false"
    expected = "true,false,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_006():
    source = '"Hello World'
    expected = "Unclosed String: Hello World"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_007():
    source = '"Hello \\x World"'
    expected = "Illegal Escape In String: Hello \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_008():
    source = "let x = 5; @ invalid"
    expected = "let,x,=,5,;,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_009():
    source = '"Hello World" "Line 1\\nLine 2" "Quote: \\"text\\""'
    expected = "Hello World,Line 1\\nLine 2,Quote: \\\"text\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_010():
    source = "+ - * / % == != < <= > >= && || ! = -> >> ( ) [ ] { } , ; :"
    expected = "+,-,*,/,%,==,!=,<,<=,>,>=,&&,||,!,=,->,>>,(,),[,],{,},,,;,:,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_011():
    source = "bool break const continue else false float for func if in int let return string true void while"
    expected = "bool,break,const,continue,else,false,float,for,func,if,in,int,let,return,string,true,void,while,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_012():
    source = "boolean integer floating truthy falsy"
    expected = "boolean,integer,floating,truthy,falsy,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_013():
    source = "_var1 my_variable _123 var_name_123 _"
    expected = "_var1,my_variable,_123,var_name_123,_,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_014():
    source = "0 00 000 123456789 -0"
    expected = "0,00,000,123456789,-,0,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_015():
    source = "1.23e10 -4.56E-3 0.0e0 1.0e5 2.0E+2"
    expected = "1.23e10,-,4.56E-3,0.0e0,1.0e5,2.0E+2,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_016():
    source = "1. 25. 100."
    expected = "1.,25.,100.,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_017():
    source = '"Escapes: \\n\\t\\r\\\\\\""'
    expected = "Escapes: \\n\\t\\r\\\\\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_018():
    source = '"This string never ends'
    expected = "Unclosed String: This string never ends"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_019():
    source = '"String with\\nnewline"'
    expected = "String with\\nnewline,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected

def test_020():
    source = '"\\z starts with illegal escape"'
    expected = "Illegal Escape In String: \\z"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_021():
    source = '"Valid start \\b invalid escape"'
    expected = "Illegal Escape In String: Valid start \\b"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_022():
    source = '"\\x illegal \\y also illegal"'
    expected = "Illegal Escape In String: \\x"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_023():
    source = """let x = 5; // This is a comment
let y = 10;"""
    expected = "let,x,=,5,;,let,y,=,10,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_024():
    source = """let /* this is a block comment */ x = 5;"""
    expected = "let,x,=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_025():
    source = """let /* this is a simple block comment */ x = 42;"""
    expected = "let,x,=,42,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_026():
    source = "let\t\tx\n=\r\n42   ;"
    expected = "let,x,=,42,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_027():
    source = "x==y&&z!=w||!flag"
    expected = "x,==,y,&&,z,!=,w,||,!,flag,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_028():
    source = "[int; 5] [string; 10]"
    expected = "[,int,;,5,],[,string,;,10,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_029():
    source = "func add(a: int, b: int) -> int"
    expected = "func,add,(,a,:,int,,,b,:,int,),->,int,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_030():
    source = "data >> filter >> map >> reduce"
    expected = "data,>>,filter,>>,map,>>,reduce,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_031():
    source = "0.0 5.0 123.456 1.0e-10 2.5E+15"
    expected = "0.0,5.0,123.456,1.0e-10,2.5E+15,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_032():
    source = '"Special chars: !@#$%^&*()_+-={}[]|:;<>?,./"'
    expected = "Special chars: !@#$%^&*()_+-={}[]|:;<>?,./,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_033():
    source = "very_long_variable_name_with_many_underscores_and_numbers_123_456"
    expected = "very_long_variable_name_with_many_underscores_and_numbers_123_456,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_034():
    source = "+-*/%<>=!"
    expected = "+,-,*,/,%,<,>=,!,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_035():
    source = "Let INT Float TRUE False"
    expected = "Let,INT,Float,TRUE,False,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_036():
    source = "let x = #invalid;"
    expected = "let,x,=,Error Token #"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_037():
    source = "x # y $ z"
    expected = "x,Error Token #"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_038():
    source = '"String with \\n escape but no closing'
    expected = "Unclosed String: String with \\n escape but no closing"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_039():
    source = '"Start \\k middle content end"'
    expected = "Illegal Escape In String: Start \\k"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_040():
    source = '"\\n\\t\\r\\\\\\"\\n"'
    expected = "\\n\\t\\r\\\\\\\"\\n,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_041():
    source = ";;;"
    expected = ";,;,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_042():
    source = 'let name: string = "Alice";'
    expected = "let,name,:,string,=,Alice,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_043():
    source = "func sum(arr: [int; 5]) -> int"
    expected = "func,sum,(,arr,:,[,int,;,5,],),->,int,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_044():
    source = "if (x > 0 && y < 10) {"
    expected = "if,(,x,>,0,&&,y,<,10,),{,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_045():
    source = "for (item in collection) {"
    expected = "for,(,item,in,collection,),{,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_046():
    source = "let x = 5; // This comment has @#$%^&*() symbols"
    expected = "let,x,=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_047():
    source = """let x = 5;
/* This is a multi-line
   block comment that spans
   several lines */
let y = 10;"""
    expected = "let,x,=,5,;,let,y,=,10,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_048():
    source = '"Tab:\\t New:\\n Return:\\r Quote:\\" Backslash:\\\\"'
    expected = "Tab:\\t New:\\n Return:\\r Quote:\\\" Backslash:\\\\,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_049():
    source = "result = (a + b * c) >= (d - e / f) && !flag"
    expected = "result,=,(,a,+,b,*,c,),>=,(,d,-,e,/,f,),&&,!,flag,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_050():
    source = "( ) [ ] { } , ; . : = ! + - * / % < >"
    expected = "(,),[,],{,},,,;,.,:,=,!,+,-,*,/,%,<,>,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_051():
    source = "_ __ ___ ____"
    expected = "_,__,___,____,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_052():
    source = "int_value float_number bool_flag string_text"
    expected = "int_value,float_number,bool_flag,string_text,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_053():
    source = "0. 0.0 00.00 123. 999.999"
    expected = "0.,0.0,00.00,123.,999.999,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_054():
    source = "2147483647 0000001 999999999"
    expected = "2147483647,0000001,999999999,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_055():
    source = "1.0e1 1.0E1 1.0e+1 1.0e-1 1.0e0 0.1e10"
    expected = "1.0e1,1.0E1,1.0e+1,1.0e-1,1.0e0,0.1e10,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_056():
    source = '"Value: 123 + 456 = 579 (100%)"'
    expected = "Value: 123 + 456 = 579 (100%),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_057():
    source = '"" \t""\n ""'
    expected = ",,,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_058():
    source = '"First\\nSecond\\tThird\\rFourth\\"Fifth\\\\Sixth"'
    expected = "First\\nSecond\\tThird\\rFourth\\\"Fifth\\\\Sixth,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_059():
    source = '"String with \\n\\t escapes but no end'
    expected = "Unclosed String: String with \\n\\t escapes but no end"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_060():
    source = '"\\a is illegal"'
    expected = "Illegal Escape In String: \\a"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_061():
    source = '"\\1 is not valid"'
    expected = "Illegal Escape In String: \\1"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_062():
    source = '"\\@ is not allowed"'
    expected = "Illegal Escape In String: \\@"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_063():
    source = "<= >= == != < >"
    expected = "<=,>=,==,!=,<,>,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_064():
    source = "flag1 && flag2 || !flag3"
    expected = "flag1,&&,flag2,||,!,flag3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_065():
    source = "data >> filter(pred) >> map(func)"
    expected = "data,>>,filter,(,pred,),>>,map,(,func,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_066():
    source = "((([[[{{{}}}}]]]))"
    expected = "(,(,(,[,[,[,{,{,{,},},},},],],],),),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_067():
    source = "arr[0] matrix[i][j] data[index + 1]"
    expected = "arr,[,0,],matrix,[,i,],[,j,],data,[,index,+,1,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_068():
    source = "func() func(a) func(a, b, c)"
    expected = "func,(,),func,(,a,),func,(,a,,,b,,,c,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_069():
    source = "x: int y: [string; 5] z: bool"
    expected = "x,:,int,y,:,[,string,;,5,],z,:,bool,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_070():
    source = 'const PI: float = 3.14159;'
    expected = "const,PI,:,float,=,3.14159,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_071():
    source = "return x + y * z;"
    expected = "return,x,+,y,*,z,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_072():
    source = "if (age >= 18 && hasLicense) {"
    expected = "if,(,age,>=,18,&&,hasLicense,),{,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_073():
    source = "while (i < length && !found) {"
    expected = "while,(,i,<,length,&&,!,found,),{,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_074():
    source = "for (element in array) {"
    expected = "for,(,element,in,array,),{,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_075():
    source = "let x = 42; // end of line comment"
    expected = "let,x,=,42,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_076():
    source = """let x = 1;
// This line is only a comment
let y = 2;"""
    expected = "let,x,=,1,;,let,y,=,2,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_077():
    source = "let a = 1; /* comment */ let b = 2;"
    expected = "let,a,=,1,;,let,b,=,2,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_078():
    source = """// First comment
// Second comment
let x = 5;"""
    expected = "let,x,=,5,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_079():
    source = """let x = 1; // line comment
/* block comment */ let y = 2;"""
    expected = "let,x,=,1,;,let,y,=,2,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_080():
    source = "let x = 5 @ let y = 10;"
    expected = "let,x,=,5,Error Token @"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_081():
    source = "valid # invalid $ tokens"
    expected = "valid,Error Token #"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_082():
    source = "let value = €invalid;"
    expected = "let,value,=,Error Token €"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_083():
    source = "result = a + b - c * d / e % f"
    expected = "result,=,a,+,b,-,c,*,d,/,e,%,f,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_084():
    source = "flag = (a > b) && (c <= d) || !(e == f)"
    expected = "flag,=,(,a,>,b,),&&,(,c,<=,d,),||,!,(,e,==,f,),EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_085():
    source = "[1, 2, 3] [true, false] []"
    expected = "[,1,,,2,,,3,],[,true,,,false,],[,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_086():
    source = '["hello", "world", "test"]'
    expected = "[,hello,,,world,,,test,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_087():
    source = """let\tx\n=\r42   ;   let   y=  "test"  ;"""
    expected = "let,x,=,42,;,let,y,=,test,;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_088():
    source = "bool int float string void let const func if else while for return break continue true false in"
    expected = "bool,int,float,string,void,let,const,func,if,else,while,for,return,break,continue,true,false,in,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_089():
    source = "func complex(a: [int; 10], b: string, c: bool) -> [float; 5]"
    expected = "func,complex,(,a,:,[,int,;,10,],,,b,:,string,,,c,:,bool,),->,[,float,;,5,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_090():
    source = '"\\n" "\\t" "\\r" "\\\\" "\\""'
    expected = "\\n,\\t,\\r,\\\\,\\\",EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_091():
    source = "42+17-8*3/2%5"
    expected = "42,+,17,-,8,*,3,/,2,%,5,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_092():
    source = "var1 v2ar va3r 4var var_1_2_3"
    expected = "var1,v2ar,va3r,4,var,var_1_2_3,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_093():
    source = "data >> filter(x > 0) >> map(x * 2) >> reduce"
    expected = "data,>>,filter,(,x,>,0,),>>,map,(,x,*,2,),>>,reduce,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_094():
    source = """func main() -> void {
    let x: int = 42;
}"""
    expected = "func,main,(,),->,void,{,let,x,:,int,=,42,;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_095():
    source = "matrix[row][col] cube[x][y][z]"
    expected = "matrix,[,row,],[,col,],cube,[,x,],[,y,],[,z,],EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_096():
    source = "obj.method1().method2().value"
    expected = "obj,.,method1,(,),.,method2,(,),.,value,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_097():
    source = '"Message:\\n\\tHello \\"World\\"!\\r\\nFrom: \\\\server\\\\"'
    expected = "Message:\\n\\tHello \\\"World\\\"!\\r\\nFrom: \\\\server\\\\,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_098():
    source = "let very_long_variable_name_that_goes_on_and_on_and_on = very_long_function_name_that_also_goes_on_and_on(very_long_parameter_name_1, very_long_parameter_name_2);"
    expected = "let,very_long_variable_name_that_goes_on_and_on_and_on,=,very_long_function_name_that_also_goes_on_and_on,(,very_long_parameter_name_1,,,very_long_parameter_name_2,),;,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_099():
    source = "( ) [ ] { } , ; . : = ! + - * / % < > <= >= == != && || >> let const func if else while for return break continue true false int float bool string void in"
    expected = "(,),[,],{,},,,;,.,:,=,!,+,-,*,/,%,<,>,<=,>=,==,!=,&&,||,>>,let,const,func,if,else,while,for,return,break,continue,true,false,int,float,bool,string,void,in,EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected


def test_100():
    source = """const MAX: int = 100;
func factorial(n: int) -> int {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}"""
    expected = "const,MAX,:,int,=,100,;,func,factorial,(,n,:,int,),->,int,{,if,(,n,<=,1,),{,return,1,;,},return,n,*,factorial,(,n,-,1,),;,},EOF"
    assert Tokenizer(source).get_tokens_as_string() == expected