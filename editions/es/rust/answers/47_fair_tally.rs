use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let sietes = Arc::new(Mutex::new(0));
    let treces = Arc::new(Mutex::new(0));
    let mut ayudantes = Vec::new();
    for parte in 0..4 {
        let s = Arc::clone(&sietes);
        let t = Arc::clone(&treces);
        ayudantes.push(thread::spawn(move || {
            let primero = parte * 500 + 1;
            let ultimo = (parte + 1) * 500;
            for n in primero..=ultimo {
                if n % 7 == 0 {
                    let mut total = s.lock().unwrap();
                    *total += n;
                }
                if n % 13 == 0 {
                    let mut total = t.lock().unwrap();
                    *total += n;
                }
            }
        }));
    }
    for h in ayudantes {
        h.join().unwrap();
    }
    println!("Los múltiplos de 7 suman {}",
        *sietes.lock().unwrap());
    println!("Los múltiplos de 13 suman {}",
        *treces.lock().unwrap());
}
