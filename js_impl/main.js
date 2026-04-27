function heavyCalculation(n) {
  const startTime = process.hrtime.bigint();
  let result = 0.0;

  for (let i = 0; i < n; i += 1) {
    result += Math.sin(i) + Math.cos(i) + Math.sqrt(i) + Math.log(i + 1);
  }

  const endTime = process.hrtime.bigint();
  const durationNs = Number(endTime - startTime);
  const durationSeconds = durationNs / 1e9;

  console.log("result: ", result);
  console.log(`duration: ${durationSeconds}s`);
  console.log(`${durationNs / n} ns per iteration`);
}

heavyCalculation(100_000_000);
