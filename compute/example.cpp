#include "geometry.h"
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>

using Triple = std::array<double, 3>;
constexpr std::array<int, 3> multiplicity{512, 1, 1};
constexpr double common = 3, extra = 24, target_bits = 15;

double triangle_bound(const Triple& side) {
    // Sides AB, BC, CA. Use the law of cosines to realize the placement.
    const auto [ab, bc, ca] = side;
    const double x = (ab*ab + ca*ca - bc*bc) / (2*ab);
    const tg_point a{0, 0}, b{ab, 0}, c{x, std::sqrt(ca*ca - x*x)};
    const tg_point sites[]{a,b,c}, edge[][2]{{a,b}, {b,c}, {c,a}};
    const tg_label labels[]{{edge[0],2,target_bits}, {edge[1],2,target_bits},
                            {edge[2],2,target_bits}};
    const double width = tg_planar_width(sites, 3);
    const double target = tg_product_price(labels, 3);
    std::vector<double> budgets;
    for (int i = 0; i < 3; ++i) {
        double budget = 2*width*common + extra*tg_planar_width(edge[i], 2);
        budgets.insert(budgets.end(), multiplicity[i], budget);
    }
    return std::exp2(tg_log2_overlap_bound(width, target, budgets.data(), budgets.size()));
}

int main() {
    std::array<tg_point, 12> polygon;
    const double step = std::acos(-1.0) / 6;
    const double radius = 0.5 / std::sin(step/2);
    for (size_t i = 0; i < polygon.size(); ++i) {
        double angle = static_cast<double>(i) * step;
        polygon[i] = {radius*std::cos(angle), radius*std::sin(angle)};
    }
    const tg_label word{polygon.data(), polygon.size(), 64};
    std::cout << std::setprecision(12)
              << "Unit-edge dodecagon width  " << tg_planar_width(word.sites, word.count)
              << "\nPrice of one 64-bit word   " << tg_product_price(&word, 1) << '\n';

    // Equalize the three contributions to the overlap bound at fixed perimeter.
    double mean_log = 0;
    for (int count : multiplicity) mean_log += std::log2(count) / 3;
    Triple optimal{};
    for (int i = 0; i < 3; ++i)
        optimal[i] = 2.0/3 + (mean_log - std::log2(multiplicity[i])) / extra;
    for (double length : optimal)
        if (length <= 0 || length >= 1) {
            std::cerr << "The stationary point lies outside the open triangle region.\n";
            return 1;
        }
    std::cout << "Equilateral overlap cap    " << triangle_bound({1,1,1})
              << "\nOptimal overlap cap        " << triangle_bound(optimal)
              << "\nExponent at t = 3/5        " << tg_rectangular_exponent(0.6, 1, 1)
              << '\n';
}
