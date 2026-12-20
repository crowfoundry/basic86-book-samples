use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let apmekletaji = Arc::new(Mutex::new(0));
    let mut durvis = Vec::new();
    for _ in 0..3 {
        let lapa = Arc::clone(&apmekletaji);
        durvis.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = lapa.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in durvis {
        d.join().unwrap();
    }
    let kopa = *apmekletaji.lock().unwrap();
    println!("Apmeklētāji šodien: {kopa}");
}
