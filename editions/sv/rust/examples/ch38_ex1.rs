use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let besokare = Arc::new(Mutex::new(0));
    let mut dorrar = Vec::new();
    for _ in 0..3 {
        let blad = Arc::clone(&besokare);
        dorrar.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = blad.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in dorrar {
        d.join().unwrap();
    }
    let totalt = *besokare.lock().unwrap();
    println!("Besökare i dag: {totalt}");
}
