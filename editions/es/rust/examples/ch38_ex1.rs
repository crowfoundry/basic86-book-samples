use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let visitantes = Arc::new(Mutex::new(0));
    let mut puertas = Vec::new();
    for _ in 0..3 {
        let hoja = Arc::clone(&visitantes);
        puertas.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = hoja.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in puertas {
        d.join().unwrap();
    }
    let total = *visitantes.lock().unwrap();
    println!("Visitantes de hoy: {total}");
}
