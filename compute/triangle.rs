// Minimize the geometric squared-overlap bound over all three-site placements.
use std::io::{self, Read};

type Triple = [f64; 3];

struct Group {
    log_count: f64,
    // Gradient of the affine exponent in simplex coordinates.
    delta: Triple,
}

fn parse(input: &str) -> Result<Vec<Group>, String> {
    fn bits(s: &str) -> Result<f64, String> {
        match s.parse::<f64>() {
            Ok(v) if v.is_finite() && v >= 0.0 => Ok(v),
            _ => Err(format!("expected a nonnegative bit count, received {s}")),
        }
    }
    fn edges(row: &[&str]) -> Result<Triple, String> {
        match row {
            [a, b, c] => Ok([bits(a)?, bits(b)?, bits(c)?]),
            _ => Err("expected three edge weights in AB, BC, CA order".into()),
        }
    }
    let mut lines = input.lines()
        .map(|s| s.split('#').next().unwrap().trim())
        .filter(|s| !s.is_empty());
    let first = lines.next().ok_or("missing target")?;
    let target = edges(&first.split_whitespace().collect::<Vec<_>>())?;
    let mut groups = Vec::new();
    for line in lines {
        let mut fields = line.split_whitespace();
        let count = fields.next().unwrap();
        let (digits, power) = match count.strip_prefix("2^") {
            Some(exponent) => (exponent, true),
            None => (count, false),
        };
        if !digits.bytes().all(|d| d.is_ascii_digit()) {
            return Err(format!("expected an integer multiplicity or 2^k, received {count}"));
        }
        let n = bits(digits)?;
        if !power && n == 0.0 {
            return Err("multiplicities must be positive".into());
        }
        let log_count = if power { n } else { n.log2() };
        let costs = edges(&fields.collect::<Vec<_>>())?;
        let delta = std::array::from_fn(|i| target[i] - costs[i]);
        groups.push(Group { log_count, delta });
    }
    if groups.is_empty() {
        return Err("missing branch groups".into());
    }
    Ok(groups)
}

struct Estimate {
    sides: Triple,
    gradient: Triple,
    value: f64,
    gap: f64,
}

fn evaluate(groups: &[Group], y: Triple) -> Estimate {
    // Each side length is 1 - y_i. Adding the other two retains short sides.
    let r = [y[1] + y[2], y[0] + y[2], y[0] + y[1]];
    let score = |g: &Group| {
        g.log_count - (r[0]*g.delta[0] + r[1]*g.delta[1] + r[2]*g.delta[2])
    };
    let peak = groups.iter().map(score).fold(f64::NEG_INFINITY, f64::max);
    let mut mass = 0.0;
    let mut gradient = [0.0; 3];
    for g in groups {
        let weight = (score(g) - peak).exp2();
        mass += weight;
        for i in 0..3 {
            gradient[i] += weight * g.delta[i];
        }
    }
    let gradient = gradient.map(|v| v / mass);
    let smallest = gradient.into_iter().fold(f64::INFINITY, f64::min);
    let gap = (0..3).map(|i| y[i] * (gradient[i] - smallest)).sum();
    Estimate { sides: r, gradient, value: peak + mass.log2(), gap }
}

// Locate a minimum of a convex function on [0, end] using directional derivatives.
fn minimize(end: f64, derivative: impl Fn(f64) -> f64) -> f64 {
    if end == 0.0 || derivative(0.0) >= 0.0 { return 0.0; }
    if derivative(end) <= 0.0 { return end; }
    let (mut lo, mut hi) = (0.0, end);
    for _ in 0..64 {
        let mid = lo + (hi - lo) / 2.0;
        if mid == lo || mid == hi { break; }
        let slope = derivative(mid);
        if slope == 0.0 { return mid; }
        if slope < 0.0 { lo = mid; } else { hi = mid; }
    }
    lo + (hi - lo) / 2.0
}

fn optimum(groups: &[Group]) -> Estimate {
    let slice = |z: f64| {
        let point = |x| evaluate(groups, [x, 1.0 - z - x, z]);
        let x = minimize(1.0 - z, |x| {
            let g = point(x).gradient;
            g[0] - g[1]
        });
        point(x)
    };
    let z = minimize(1.0, |z| {
        let g = slice(z).gradient;
        // At a slice minimum, positive mass is on a cheapest free coordinate.
        g[2] - g[0].min(g[1])
    });
    slice(z)
}

fn cap(log_sum: f64) -> String {
    let value = log_sum.min(0.0).exp2();
    if value == 0.0 { "null".into() } else { format!("{value:?}") }
}

fn run() -> Result<(), String> {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).map_err(|e| e.to_string())?;
    let groups = parse(&input)?;
    let base = evaluate(&groups, [1.0 / 3.0; 3]);
    let best = optimum(&groups);
    let lower = best.value - best.gap;
    if !base.value.is_finite() || !best.value.is_finite() || !lower.is_finite() {
        return Err("exponent or derivative outside the floating-point range".into());
    }
    println!("{{");
    println!("  \"sides\": {:?},", best.sides);
    println!("  \"equilateral_log2_sum\": {:?},", base.value);
    println!("  \"log2_sum\": {:?},", best.value);
    println!("  \"tangent_lower_log2\": {lower:?},");
    println!("  \"gap_bits\": {:?},", best.gap);
    println!("  \"equilateral_squared_cap\": {},", cap(base.value));
    println!("  \"squared_cap\": {}", cap(best.value));
    println!("}}");
    Ok(())
}

fn main() {
    if let Err(e) = run() {
        eprintln!("{e}");
        std::process::exit(1);
    }
}
