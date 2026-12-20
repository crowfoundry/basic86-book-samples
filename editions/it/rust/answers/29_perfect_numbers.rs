fn somma_divisori(n: u32) -> u32 {
    // i divisori vanno a coppie: d e n / d,
    // quindi basta arrivare alla radice quadrata
    let mut somma = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            somma += d;
            let altro = n / d;
            if altro != d {
                somma += altro;
            }
        }
        d += 1;
    }
    somma
}

fn main() {
    for n in 2..10000 {
        if somma_divisori(n) == n {
            println!("{n} è perfetto");
        }
    }
}
