package main

import (
	"fmt"
	"math"
	"time"
)

func heavyCalculation(n int) {
	startTime := time.Now()
	result := 0.0

	for i := 0; i < n; i++ {
		fi := float64(i)
		result += math.Sin(fi) + math.Cos(fi) + math.Sqrt(fi) + math.Log(fi+1)
	}

	endTime := time.Now()
	elapsed := endTime.Sub(startTime)

	fmt.Println("result: ", result)
	fmt.Printf("duration: %fs\n", elapsed.Seconds())
	fmt.Printf("%f ns per iteration\n", float64(elapsed.Nanoseconds())/float64(n))
}

func main() {
	heavyCalculation(100_000_000)
}
