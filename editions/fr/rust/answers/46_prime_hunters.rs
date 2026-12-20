use std::thread;

fn est_premier(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    let mut chasseurs = Vec::new();
    for partie in 0..4 {
        chasseurs.push(thread::spawn(move || {
            let mut trouves = 0;
            let premier = partie * 1000 + 1;
            let dernier = (partie + 1) * 1000;
            for n in premier..=dernier {
                if est_premier(n) {
                    trouves += 1;
                }
            }
            trouves
        }));
    }
    let mut total = 0;
    let mut partie = 1;
    for h in chasseurs {
        let trouves = h.join().unwrap();
        println!(
            "Chasseur {partie} : {trouves} premiers"
        );
        total += trouves;
        partie += 1;
    }
    println!("Nombres premiers de 1 à 4000 : {total}");
}
