fn e_pari(n: i32) -> bool {
    n % 2 == 0
}

fn e_weekend(giorno: i32) -> bool {
    giorno == 6 || giorno == 7
}

fn main() {
    println!("{} {}", e_pari(86), e_pari(87));
    for giorno in 5..=7 {
        if e_weekend(giorno) {
            println!("Giorno {giorno}: giro lungo");
        } else {
            println!("Giorno {giorno}: c'è scuola");
        }
    }
}
