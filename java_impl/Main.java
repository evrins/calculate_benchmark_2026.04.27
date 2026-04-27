public class Main {
    private static void heavyCalculation(int n) {
        long startTime = System.nanoTime();
        double result = 0.0;

        for (int i = 0; i < n; i++) {
            double fi = (double) i;
            result += Math.sin(fi) + Math.cos(fi) + Math.sqrt(fi) + Math.log(fi + 1.0);
        }

        long durationNs = System.nanoTime() - startTime;
        double durationSeconds = durationNs / 1e9;

        System.out.println("result: " + result);
        System.out.println("duration: " + durationSeconds + "s");
        System.out.println((double) durationNs / n + " ns per iteration");
    }

    public static void main(String[] args) {
        heavyCalculation(100_000_000);
    }
}
