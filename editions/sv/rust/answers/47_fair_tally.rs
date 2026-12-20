use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let sjuor = Arc::new(Mutex::new(0));
    let trettonor = Arc::new(Mutex::new(0));
    let mut hjalparna = Vec::new();
    for del in 0..4 {
        let s = Arc::clone(&sjuor);
        let t = Arc::clone(&trettonor);
        hjalparna.push(thread::spawn(move || {
            let forsta = del * 500 + 1;
            let sista = (del + 1) * 500;
            for n in forsta..=sista {
                if n % 7 == 0 {
                    let mut totalt = s.lock().unwrap();
                    *totalt += n;
                }
                if n % 13 == 0 {
                    let mut totalt = t.lock().unwrap();
                    *totalt += n;
                }
            }
        }));
    }
    for h in hjalparna {
        h.join().unwrap();
    }
    println!("Summan av alla multiplar av 7: {}",
        *sjuor.lock().unwrap());
    println!("Summan av alla multiplar av 13: {}",
        *trettonor.lock().unwrap());
}
