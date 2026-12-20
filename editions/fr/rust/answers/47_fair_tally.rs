use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let multiples7 = Arc::new(Mutex::new(0));
    let multiples13 = Arc::new(Mutex::new(0));
    let mut aides = Vec::new();
    for partie in 0..4 {
        let s = Arc::clone(&multiples7);
        let t = Arc::clone(&multiples13);
        aides.push(thread::spawn(move || {
            let premier = partie * 500 + 1;
            let dernier = (partie + 1) * 500;
            for n in premier..=dernier {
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
    for h in aides {
        h.join().unwrap();
    }
    println!("La somme des multiples de 7 : {}",
        *multiples7.lock().unwrap());
    println!("La somme des multiples de 13 : {}",
        *multiples13.lock().unwrap());
}
