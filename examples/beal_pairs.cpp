// OpenAI, Beal's conjecture and primes of order three, Section 2.
// Enumerates the case of at most one exponent equal to 3 below 2^57.
// c++ -std=c++17 -O3 beal_pairs.cpp -o beal_pairs && ./beal_pairs
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <unordered_set>
#include <vector>

using Integer = std::uint64_t;

int main() {
    constexpr Integer N = Integer{1} << 57;
    std::set<Integer> powers{1};
    std::unordered_set<Integer> allowed{1};
    for (Integer b = 2; b*b*b < N; ++b) {
        allowed.insert(b*b*b);
        if (b >= (1 << 15)) continue;
        for (Integer x = b*b*b*b; x < N; x *= b) {
            powers.insert(x);
            allowed.insert(x);
            if (x > (N-1)/b) break;
        }
    }
    // Every allowed integer has an allowed residue. Check full membership afterwards.
    constexpr Integer R = 64*27*25*7*13;
    std::vector<bool> residues(R);
    for (Integer x : allowed) residues[x % R] = true;
    std::vector<Integer> sorted(powers.begin(), powers.end());
    Integer hits[2]{}, primitive[2]{};
    for (auto i = sorted.begin(); i != sorted.end(); ++i) {
        for (auto j = i; j != sorted.end(); ++j) {
            std::array<Integer,2> values{*i + *j, *j - *i};
            for (int k = 0; k < 2; ++k) {
                Integer w = values[k];
                if (residues[w % R] && allowed.count(w)) {
                    ++hits[k];
                    primitive[k] += std::gcd(*i, *j) == 1;
                }
            }
        }
    }
    Integer s = sorted.size();
    std::cout << "S " << s << " T " << allowed.size()
              << " pairs " << s*(s+1)/2 << '\n';
    std::cout << "sum " << hits[0] << " primitive " << primitive[0]
              << "\ndifference " << hits[1] << " primitive " << primitive[1] << '\n';
}
