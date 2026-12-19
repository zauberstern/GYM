#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using ll = long long;
using ld = long double;

// Compile: g++ -std=c++20 -O2 -Wall -Wextra -Wshadow -fsanitize=address,undefined solution.cpp -o solution
void solve() {
    int n;
    if (!(cin >> n)) return;
    vector<ll> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    // TODO: Write invariant comment before implementing optimal O(N log N) logic
    cout << accumulate(a.begin(), a.end(), 0LL) << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t = 1;
    // cin >> t;
    while (t--) solve();
    return 0;
}
