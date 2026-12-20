fn racine_numerique(depart: u64) -> u64 {
    let mut n = depart;
    while n >= 10 {
        let mut somme = 0;
        for c in n.to_string().chars() {
            somme += c as u64 - '0' as u64;
        }
        n = somme;
    }
    n
}

fn main() {
    println!("1986 -> {}", racine_numerique(1986));
}
