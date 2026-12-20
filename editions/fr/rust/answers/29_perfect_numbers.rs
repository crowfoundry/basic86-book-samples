fn somme_diviseurs(n: u32) -> u32 {
    // les diviseurs vont par paires : d et n / d,
    // donc on s'arrête à la racine carrée
    let mut somme = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            somme += d;
            let autre = n / d;
            if autre != d {
                somme += autre;
            }
        }
        d += 1;
    }
    somme
}

fn main() {
    for n in 2..10000 {
        if somme_diviseurs(n) == n {
            println!("{n} est parfait");
        }
    }
}
