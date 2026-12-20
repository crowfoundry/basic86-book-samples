use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let visiteurs = Arc::new(Mutex::new(0));
    let mut portes = Vec::new();
    for _ in 0..3 {
        let feuille = Arc::clone(&visiteurs);
        portes.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = feuille.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in portes {
        d.join().unwrap();
    }
    let total = *visiteurs.lock().unwrap();
    println!("Visiteurs aujourd'hui : {total}");
}
