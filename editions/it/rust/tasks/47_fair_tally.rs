// MISSIONE: Il conteggio onesto
// PUNTI: 30
// LIBRO: 38
// OBIETTIVO: Quattro thread si dividono i numeri da 1 a 2000 (500 ciascuno). Ogni
// multiplo di 7 va sommato a un totale condiviso e ogni multiplo di 13 a
// un altro, tutti e due tenuti in Arc<Mutex<...>>. Stampa i due totali
// dopo il join.
// ATTESO:
// Somma dei multipli di 7: 285285
// Somma dei multipli di 13: 153153
// FINE
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let multipli_7 = Arc::new(Mutex::new(0));
    // TODO: un secondo totale, quattro thread con i loro clone, e i 13.
    let s = Arc::clone(&multipli_7);
    let aiutante = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut totale = s.lock().unwrap();
                *totale += n;
            }
        }
    });
    aiutante.join().unwrap();
    println!("Somma dei multipli di 7: {}", *multipli_7.lock().unwrap());
}
