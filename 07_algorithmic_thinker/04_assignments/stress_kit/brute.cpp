#include <iostream>
using namespace std;

using ll = long long;

// Obviously-correct brute-force oracle (O(N^2) / exponential) used by stress.sh
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    if (!(cin >> n)) return 0;
    ll ans = 0;
    for (int i = 0; i < n; ++i) {
        ll x;
        cin >> x;
        ans += x;
    }
    cout << ans << "\n";
    return 0;
}
