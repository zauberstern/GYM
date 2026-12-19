#include <cstdint>
#include <iostream>
#include <random>
#include <string>
using namespace std;

// Seeded deterministic random test generator (pass seed as argv[1])
int main(int argc, char* argv[]) {
    uint64_t seed = (argc > 1) ? stoull(argv[1]) : 42ULL;
    mt19937_64 rng(seed);
    int n = uniform_int_distribution<int>(1, 12)(rng);
    cout << n << "\n";
    for (int i = 0; i < n; ++i) {
        cout << uniform_int_distribution<int>(-100, 100)(rng) << (i + 1 == n ? '\n' : ' ');
    }
    return 0;
}
