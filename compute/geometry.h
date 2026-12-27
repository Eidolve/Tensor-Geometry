#ifndef TG_GEOMETRY_H
#define TG_GEOMETRY_H

#include <stddef.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct { double x, y; } tg_point;
typedef struct {
    const tg_point *sites;
    size_t count;
    double bits;  /* log2 of the shared alphabet size */
} tg_label;

/* All inputs are borrowed. Invalid arguments or allocation failure give NaN. */

/* Nonempty finite planar placement. A single point has width zero. */
double tg_planar_width(const tg_point *points, size_t n);

/* Sum of bits times width for independent labels. The empty sum is zero. */
double tg_product_price(const tg_label *labels, size_t n);

/* Base-two logarithm of an upper bound on squared overlap.
   Width is positive, costs are nonnegative, and at least one branch is required. */
double tg_log2_overlap_bound(double width, double target,
                             const double *budgets, size_t n);

/* Shape weights for (N^c by N^a) times (N^a by N^b), dimensions rounded up. */
double tg_rectangular_exponent(double a, double b, double c);

#ifdef __cplusplus
}
#endif
#endif
