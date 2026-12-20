// UPPGIFT: Primtalsjägarna
// POÄNG: 30
// BOK: 37
// MÅL: Starta fyra trådar. Tråd 1 räknar primtalen från 1 till 1000, tråd 2
// från 1001 till 2000, och så vidare. main väntar in dem med join i tur
// och ordning och skriver ut varje antal och summan.
// FÖRVÄNTAT:
// Jägare 1: 168 primtal
// Jägare 2: 135 primtal
// Jägare 3: 127 primtal
// Jägare 4: 120 primtal
// Primtal från 1 till 4000: 550
// SLUT
use std::thread;

fn ar_primtal(n: u32) -> bool {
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
    // En tråd för 1 till 1000. TODO: fyra trådar i en Vec med handtag.
    let jagare = thread::spawn(move || {
        let mut hittade = 0;
        for n in 1..=1000 {
            if ar_primtal(n) {
                hittade += 1;
            }
        }
        hittade
    });
    let hittade = jagare.join().unwrap();
    println!("Jägare 1: {hittade} primtal");
}
