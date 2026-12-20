use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let visitatori = Arc::new(Mutex::new(0));
    let mut porte = Vec::new();
    for _ in 0..3 {
        let foglio = Arc::clone(&visitatori);
        porte.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = foglio.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in porte {
        d.join().unwrap();
    }
    let totale = *visitatori.lock().unwrap();
    println!("Visitatori di oggi: {totale}");
}
