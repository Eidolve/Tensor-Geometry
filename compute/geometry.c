#include "geometry.h"
#include <float.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

static int lexicographic(const void *left, const void *right) {
    const tg_point *a = left, *b = right;
    if (a->x != b->x) return a->x < b->x ? -1 : 1;
    return (a->y > b->y) - (a->y < b->y);
}

/* Divide differences by a common length before taking cross products.
   Keep the original coordinates for sorting and final edge lengths. */
static long double turn(tg_point a, tg_point b, tg_point c, long double scale) {
    long double x = ((long double)b.x - a.x) / scale;
    long double y = ((long double)b.y - a.y) / scale;
    long double u = ((long double)c.x - a.x) / scale;
    long double v = ((long double)c.y - a.y) / scale;
    return x * v - y * u;
}

static long double chain(const tg_point *points, size_t n, tg_point *stack,
                         long double scale, int reverse) {
    size_t size = 0;
    for (size_t i = 0; i < n; ++i) {
        tg_point p = points[reverse ? n - 1 - i : i];
        while (size >= 2 && turn(stack[size-2], stack[size-1], p, scale) <= 0)
            --size;
        stack[size++] = p;
    }
    long double length = 0;
    for (size_t i = 1; i < size; ++i) {
        long double dx = (long double)stack[i].x - stack[i-1].x;
        long double dy = (long double)stack[i].y - stack[i-1].y;
        length += hypotl(dx / scale, dy / scale);
    }
    return length;
}

static long double width(const tg_point *points, size_t n) {
    if (!points || !n || n > SIZE_MAX / sizeof(tg_point) / 2) return NAN;
    long double scale = 0;
    for (size_t i = 0; i < n; ++i) {
        if (!isfinite(points[i].x) || !isfinite(points[i].y)) return NAN;
        long double dx = (long double)points[i].x - points[0].x;
        long double dy = (long double)points[i].y - points[0].y;
        scale = fmaxl(scale, fmaxl(fabsl(dx), fabsl(dy)));
    }
    if (scale == 0 || !isfinite(scale)) return scale;
    if (n == 2)
        return hypotl((long double)points[0].x - points[1].x,
                      (long double)points[0].y - points[1].y);

    tg_point *p = malloc(2 * n * sizeof(*p));
    if (!p) return NAN;
    for (size_t i = 0; i < n; ++i) p[i] = points[i];
    qsort(p, n, sizeof(*p), lexicographic);
    size_t unique = 1;
    for (size_t i = 1; i < n; ++i)
        if (lexicographic(&p[i], &p[unique-1])) p[unique++] = p[i];

    long double lower = chain(p, unique, p+n, scale, 0);
    long double upper = chain(p, unique, p+n, scale, 1);
    free(p);
    return scale * ((lower + upper) / 2);
}

static double as_double(long double x) {
    if (x > DBL_MAX) return INFINITY;
    if (x < -DBL_MAX) return -INFINITY;
    return (double)x;
}

double tg_planar_width(const tg_point *points, size_t n) {
    return as_double(width(points, n));
}

double tg_product_price(const tg_label *labels, size_t n) {
    if (!labels && n) return NAN;
    long double price = 0;
    for (size_t i = 0; i < n; ++i) {
        const tg_label *label = labels + i;
        if (!isfinite(label->bits) || label->bits < 0) return NAN;
        long double w = width(label->sites, label->count);
        if (isnan(w)) return NAN;
        if (label->bits > 0) price += w * label->bits;
    }
    return as_double(price);
}

double tg_log2_overlap_bound(double width, double target,
                             const double *budgets, size_t n) {
    if (!budgets || !n || !isfinite(width) || width <= 0 ||
        !isfinite(target) || target < 0) return NAN;

    long double peak = 0;
    for (size_t i = 0; i < n; ++i) {
        if (!isfinite(budgets[i]) || budgets[i] < 0) return NAN;
        if (budgets[i] > peak) peak = budgets[i];
    }
    if (peak >= target) return 0;
    long double sum = 0;
    for (size_t i = 0; i < n; ++i)
        sum += exp2l((budgets[i] - peak) / width);
    return as_double(fminl(0, (peak - target) / width + log2l(sum)));
}

static void descending(long double *x, long double *y) {
    if (*x < *y) {
        long double t = *x;
        *x = *y;
        *y = t;
    }
}

double tg_rectangular_exponent(double a, double b, double c) {
    if (!isfinite(a) || !isfinite(b) || !isfinite(c)) return NAN;
    long double x = fmax(a, 0), y = fmax(b, 0), z = fmax(c, 0);
    descending(&x, &y);
    descending(&y, &z);
    descending(&x, &y);
    if (z == 0) return as_double(x + y);

    /* Divide the threshold (x+y)z-xy by xy. On the active branch z/y > 1/2. */
    long double gap = z / x - (y - z) / y;
    if (gap <= 0) return as_double(x + y);
    return as_double(x + y + x * (gap * gap / (4 * (z / y))));
}
