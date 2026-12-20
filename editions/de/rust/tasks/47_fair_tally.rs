// AUFGABE: Die faire Strichliste
// PUNKTE: 30
// BUCH: 38
// ZIEL: Vier Threads teilen sich die Zahlen 1 bis 2000 (je 500). Jedes
// Vielfache von 7 kommt in eine gemeinsame Summe und jedes Vielfache von
// 13 in eine andere, beide in Arc<Mutex<...>>. Gib nach dem join beide
// Summen aus.
// ERWARTET:
// Alle Vielfachen von 7 ergeben 285285
// Alle Vielfachen von 13 ergeben 153153
// ENDE
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let siebener = Arc::new(Mutex::new(0));
    // TODO: eine zweite Summe, vier Threads mit Klonen, und die 13er.
    let s = Arc::clone(&siebener);
    let helfer = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut gesamt = s.lock().unwrap();
                *gesamt += n;
            }
        }
    });
    helfer.join().unwrap();
    println!("Alle Vielfachen von 7 ergeben {}", *siebener.lock().unwrap());
}
