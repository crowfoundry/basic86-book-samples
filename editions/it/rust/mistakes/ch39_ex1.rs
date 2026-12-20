fn radice_cifre(inizio: u64) -> u64 {
    let mut n = inizio;
    while n >= 10 {
        let mut somma = 0;
        for c in n.to_string().chars() {
            somma += c as u64 - '0' as u64;
        }
        n = somma;
    }
    n
}

fn main() {
    println!("1986 -> {}", radice_cifre(1986));
}
