import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);

        while (true) {
            System.out.print("Please enter a number: ");
            long n = scan.nextLong();
            functions f = new functions(n);
        }
    }
}