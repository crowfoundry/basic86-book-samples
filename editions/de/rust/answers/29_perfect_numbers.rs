fn teilersumme(n: u32) -> u32 {
    // Teiler kommen paarweise: d und n / d,
    // also reicht es bis zur Quadratwurzel
    let mut summe = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            summe += d;
            let anderer = n / d;
            if anderer != d {
                summe += anderer;
            }
        }
        d += 1;
    }
    summe
}

fn main() {
    for n in 2..10000 {
        if teilersumme(n) == n {
            println!("{n} ist vollkommen");
        }
    }
}
