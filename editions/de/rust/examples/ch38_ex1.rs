use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let besucher = Arc::new(Mutex::new(0));
    let mut tueren = Vec::new();
    for _ in 0..3 {
        let zettel = Arc::clone(&besucher);
        tueren.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = zettel.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in tueren {
        d.join().unwrap();
    }
    let gesamt = *besucher.lock().unwrap();
    println!("Besucher heute: {gesamt}");
}
