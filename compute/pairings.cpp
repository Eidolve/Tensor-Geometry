// Exact least-squares energy for two fixed rational first factors.
// Input: q, then q-by-q M and C, both in row-major order. See ../notes/pairings.md.
#include <gmpxx.h>
#include <iostream>
#include <vector>

using Row = std::vector<mpq_class>;
using Matrix = std::vector<Row>;

// The design columns are M_ij delta_ka and C_ik delta_ja.
// Each projected target column is indexed by l. No q^4 array is formed.
mpq_class captured(const Matrix& m, const Matrix& c) {
    const size_t q = m.size();
    Matrix g(2*q, Row(2*q)), rhs(2*q, Row(q));
    mpq_class m2=0, c2=0;
    for (size_t i=0;i<q;++i) {
        for (size_t a=0;a<q;++a) {
            m2 += m[i][a]*m[i][a];
            c2 += c[i][a]*c[i][a];
            rhs[a][i]=m[i][a];
            rhs[q+a][i]=c[i][a];
            for (size_t b=0;b<q;++b) g[a][q+b] += c[i][a]*m[i][b];
        }
    }
    for (size_t a=0;a<q;++a) {
        g[a][a]=m2;
        g[q+a][q+a]=c2;
        for (size_t b=0;b<q;++b) g[q+b][a]=g[a][q+b];
    }

    // The residual Gram matrix is positive semidefinite. A zero pivot is
    // a dependent column, including exactly coincident branch directions.
    mpq_class energy=0;
    for (size_t i=0;i<2*q;++i) {
        const mpq_class pivot=g[i][i];
        if (pivot==0) continue;
        for (const auto& v:rhs[i]) energy += v*v/pivot;
        for (size_t j=i+1;j<2*q;++j) {
            if (g[j][i]==0) continue;
            const mpq_class factor=g[j][i]/pivot;
            for (size_t a=i+1;a<2*q;++a) g[j][a]-=factor*g[i][a];
            for (size_t a=0;a<q;++a) rhs[j][a]-=factor*rhs[i][a];
        }
    }
    return energy;
}

int main() {
    long n;
    if (!(std::cin>>n) || n<2) {
        std::cerr<<"Expected an integer q >= 2 followed by two square matrices.\n";
        return 1;
    }
    const size_t q=static_cast<size_t>(n);
    Matrix m(q,Row(q)),c(q,Row(q));
    for (Matrix* a : {&m,&c}) for (Row& row : *a) for (auto& x : row) {
        if (!(std::cin>>x) || x.get_den()==0) {
            std::cerr<<"Expected an integer or a rational such as -3/5.\n";
            return 1;
        }
        x.canonicalize();
    }
    mpq_class energy=captured(m,c);
    const mpq_class size=mpq_class(n)*n;
    std::cout<<"Captured energy    "<<energy
             <<"\nSquared projection "<<energy/size
             <<"\nRelative error     "<<1-energy/size<<'\n';
}
