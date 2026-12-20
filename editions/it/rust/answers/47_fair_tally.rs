use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let multipli_7 = Arc::new(Mutex::new(0));
    let multipli_13 = Arc::new(Mutex::new(0));
    let mut aiutanti = Vec::new();
    for parte in 0..4 {
        let s = Arc::clone(&multipli_7);
        let t = Arc::clone(&multipli_13);
        aiutanti.push(thread::spawn(move || {
            let primo = parte * 500 + 1;
            let ultimo = (parte + 1) * 500;
            for n in primo..=ultimo {
                if n % 7 == 0 {
                    let mut totale = s.lock().unwrap();
                    *totale += n;
                }
                if n % 13 == 0 {
                    let mut totale = t.lock().unwrap();
                    *totale += n;
                }
            }
        }));
    }
    for h in aiutanti {
        h.join().unwrap();
    }
    println!("Somma dei multipli di 7: {}",
        *multipli_7.lock().unwrap());
    println!("Somma dei multipli di 13: {}",
        *multipli_13.lock().unwrap());
}
