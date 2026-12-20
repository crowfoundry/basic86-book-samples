// UPPGIFT: Rättvis räkning
// POÄNG: 30
// BOK: 38
// MÅL: Fyra trådar delar på talen 1 till 2000 (500 var). Varje multipel av 7
// läggs till en gemensam summa och varje multipel av 13 till en annan,
// båda i Arc<Mutex<...>>. Skriv ut båda summorna efter join.
// FÖRVÄNTAT:
// Summan av alla multiplar av 7: 285285
// Summan av alla multiplar av 13: 153153
// SLUT
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let sjuor = Arc::new(Mutex::new(0));
    // TODO: en andra summa, fyra trådar med kloner, och 13-orna.
    let s = Arc::clone(&sjuor);
    let hjalpare = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut totalt = s.lock().unwrap();
                *totalt += n;
            }
        }
    });
    hjalpare.join().unwrap();
    println!("Summan av alla multiplar av 7: {}", *sjuor.lock().unwrap());
}
