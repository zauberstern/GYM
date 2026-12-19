#!/usr/bin/env bash
# Russian ICPC Stress-Testing Loop (ITMO / Um_nik Standard)
# Compiles solution.cpp, brute.cpp, and gen.cpp with ASan/UBSan and runs N seeded tests.
set -euo pipefail

TESTS="${1:-1000}"
CXX="${CXX:-g++}"
FLAGS="-std=c++20 -O2 -Wall -Wextra -Wshadow -fsanitize=address,undefined"

echo "[STRESS] Compiling with $CXX $FLAGS ..."
$CXX $FLAGS solution.cpp -o /tmp/gym_sol
$CXX $FLAGS brute.cpp -o /tmp/gym_brute
$CXX -std=c++20 -O2 gen.cpp -o /tmp/gym_gen

for ((i = 1; i <= TESTS; ++i)); do
    /tmp/gym_gen "$i" > /tmp/gym_in.txt
    /tmp/gym_sol < /tmp/gym_in.txt > /tmp/gym_out_sol.txt
    /tmp/gym_brute < /tmp/gym_in.txt > /tmp/gym_out_brute.txt
    if ! diff -w /tmp/gym_out_sol.txt /tmp/gym_out_brute.txt > /dev/null; then
        echo "[STRESS] COUNTEREXAMPLE FOUND ON SEED $i!"
        echo "--- INPUT ---"
        cat /tmp/gym_in.txt
        echo "--- SOLUTION ---"
        cat /tmp/gym_out_sol.txt
        echo "--- BRUTE ORACLE ---"
        cat /tmp/gym_out_brute.txt
        exit 1
    fi
done

echo "[STRESS] PASSED $TESTS/$TESTS randomized tests with zero diff and zero UB!"
