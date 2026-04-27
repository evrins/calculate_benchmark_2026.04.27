#include <chrono>
#include <cmath>
#include <cstddef>
#include <iostream>

void heavy_calculation(std::size_t n) {
    const auto start_time = std::chrono::steady_clock::now();
    double result = 0.0;

    for (std::size_t i = 0; i < n; ++i) {
        const double fi = static_cast<double>(i);
        result += std::sin(fi) + std::cos(fi) + std::sqrt(fi) + std::log(fi + 1.0);
    }

    const auto end_time = std::chrono::steady_clock::now();
    const std::chrono::duration<double> duration = end_time - start_time;

    std::cout << "result: " << result << '\n';
    std::cout << "duration: " << duration.count() << "s\n";
    std::cout << duration.count() * 1e9 / static_cast<double>(n)
              << " ns per iteration\n";
}

int main() {
    heavy_calculation(100'000'000);
    return 0;
}
