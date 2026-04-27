using System.Diagnostics;

static void HeavyCalculation(int n)
{
    Stopwatch stopwatch = Stopwatch.StartNew();
    double result = 0.0;

    for (int i = 0; i < n; i++)
    {
        double fi = i;
        result += Math.Sin(fi) + Math.Cos(fi) + Math.Sqrt(fi) + Math.Log(fi + 1.0);
    }

    stopwatch.Stop();
    double durationSeconds = stopwatch.Elapsed.TotalSeconds;

    Console.WriteLine($"result: {result}");
    Console.WriteLine($"duration: {durationSeconds}s");
    Console.WriteLine($"{durationSeconds * 1e9 / n} ns per iteration");
}

HeavyCalculation(100_000_000);
