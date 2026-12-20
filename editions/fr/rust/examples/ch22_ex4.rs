fn est_pair(n: i32) -> bool {
    n % 2 == 0
}

fn est_week_end(jour: i32) -> bool {
    jour == 6 || jour == 7
}

fn main() {
    println!("{} {}", est_pair(86), est_pair(87));
    for jour in 5..=7 {
        if est_week_end(jour) {
            println!("Jour {jour} : longue promenade");
        } else {
            println!("Jour {jour} : d'abord l'école");
        }
    }
}
