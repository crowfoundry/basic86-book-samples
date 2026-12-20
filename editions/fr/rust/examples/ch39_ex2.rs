fn racine_numerique(depart: u64) -> u64 {
    let mut n = depart;
    while n >= 10 {
        let mut somme = 0;
        while n > 0 {
            somme += n % 10;
            n /= 10;
        }
        n = somme;
    }
    n
}

fn main() {
    println!("86 -> {}", racine_numerique(86));
    println!("1986 -> {}", racine_numerique(1986));
    println!("2026 -> {}", racine_numerique(2026));
    println!("999999 -> {}", racine_numerique(999999));
}
