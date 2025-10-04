import java.util.Scanner;

public class io {
    private static Scanner scanner = new Scanner(System.in);

    public static void print(String str) {
        System.out.println(str);
    }

    public static String input() {
        return scanner.nextLine();
    }

    public static String int2str(int value) {
        return String.valueOf(value);
    }

    public static int str2int(String str) {
        return Integer.parseInt(str);
    }

    public static String float2str(float value) {
        return String.valueOf(value);
    }

    public static float str2float(String str) {
        return Float.parseFloat(str);
    }

    public static String bool2str(boolean value) {
        return String.valueOf(value);
    }
}
