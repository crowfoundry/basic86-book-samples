// MISSIONE: Cacciatori di numeri primi
// PUNTI: 30
// LIBRO: 37
// OBIETTIVO: Fai partire quattro thread. Il thread 1 conta i numeri primi da 1 a
// 1000, il thread 2 da 1001 a 2000, e così via. Il main li aspetta in
// ordine con join, stampa ogni conteggio e il totale.
// ATTESO:
// Cacciatore 1: 168 primi
// Cacciatore 2: 135 primi
// Cacciatore 3: 127 primi
// Cacciatore 4: 120 primi
// Primi da 1 a 4000: 550
// FINE
use std::thread;

fn e_primo(n: u32) -> bool {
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
    // Un thread per 1-1000. TODO: quattro thread in un Vec di maniglie.
    let cacciatore = thread::spawn(move || {
        let mut trovati = 0;
        for n in 1..=1000 {
            if e_primo(n) {
                trovati += 1;
            }
        }
        trovati
    });
    let trovati = cacciatore.join().unwrap();
    println!("Cacciatore 1: {trovati} primi");
}
