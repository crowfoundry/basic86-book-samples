fn somme_chiffres(depart: u32) -> u32 {
    let mut n = depart;
    let mut somme = 0;
    while n > 0 {
        somme += n % 10;
        n /= 10;
    }
    somme
}

fn main() {
    println!("1986 : {}", somme_chiffres(1986));
    println!("2026 : {}", somme_chiffres(2026));
    println!("99999 : {}", somme_chiffres(99999));
}
