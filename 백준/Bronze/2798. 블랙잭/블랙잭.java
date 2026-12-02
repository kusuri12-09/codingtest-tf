import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int m = sc.nextInt();

        int[] card = new int[n];
        for (int i=0;i<n;i++) {
            card[i] = sc.nextInt();
        }

        int res = 0;
        for (int i=0;i<n;i++) {
            for (int j=i+1;j<n;j++) {
                for (int k=j+1;k<n;k++) {
                    int sum = card[i] + card[j] + card[k];

                    if (sum <= m && sum > res) {
                        res = sum;
                    }
                }
            }
        }

        System.out.println(res);
    }
}
