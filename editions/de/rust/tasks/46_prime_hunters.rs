// AUFGABE: Die Primzahljäger
// PUNKTE: 30
// BUCH: 37
// ZIEL: Starte vier Threads. Thread 1 zählt die Primzahlen von 1 bis 1000,
// Thread 2 von 1001 bis 2000 und so weiter. main wartet mit join der
// Reihe nach auf sie und gibt jede Anzahl und die Summe aus.
// ERWARTET:
// Jäger 1: 168 Primzahlen
// Jäger 2: 135 Primzahlen
// Jäger 3: 127 Primzahlen
// Jäger 4: 120 Primzahlen
// Primzahlen von 1 bis 4000: 550
// ENDE
use std::thread;

fn ist_primzahl(n: u32) -> bool {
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
    // Ein Thread für 1 bis 1000. TODO: vier Threads in einem Vec von Griffen.
    let jaeger = thread::spawn(move || {
        let mut gefunden = 0;
        for n in 1..=1000 {
            if ist_primzahl(n) {
                gefunden += 1;
            }
        }
        gefunden
    });
    let gefunden = jaeger.join().unwrap();
    println!("Jäger 1: {gefunden} Primzahlen");
}
