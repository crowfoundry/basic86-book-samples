use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let sevens = Arc::new(Mutex::new(0));
    let thirteens = Arc::new(Mutex::new(0));
    let mut helpers = Vec::new();
    for part in 0..4 {
        let s = Arc::clone(&sevens);
        let t = Arc::clone(&thirteens);
        helpers.push(thread::spawn(move || {
            let first = part * 500 + 1;
            let last = (part + 1) * 500;
            for n in first..=last {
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
    for h in helpers {
        h.join().unwrap();
    }
    println!("Multiples of 7 add up to {}",
        *sevens.lock().unwrap());
    println!("Multiples of 13 add up to {}",
        *thirteens.lock().unwrap());
}
