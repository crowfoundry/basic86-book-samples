use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let septinieki = Arc::new(Mutex::new(0));
    let trispadsmitnieki = Arc::new(Mutex::new(0));
    let mut palidzi = Vec::new();
    for dala in 0..4 {
        let s = Arc::clone(&septinieki);
        let t = Arc::clone(&trispadsmitnieki);
        palidzi.push(thread::spawn(move || {
            let pirmais = dala * 500 + 1;
            let pedejais = (dala + 1) * 500;
            for n in pirmais..=pedejais {
                if n % 7 == 0 {
                    let mut kopa = s.lock().unwrap();
                    *kopa += n;
                }
                if n % 13 == 0 {
                    let mut kopa = t.lock().unwrap();
                    *kopa += n;
                }
            }
        }));
    }
    for h in palidzi {
        h.join().unwrap();
    }
    println!("Skaitļa 7 daudzkārtņu summa: {}",
        *septinieki.lock().unwrap());
    println!("Skaitļa 13 daudzkārtņu summa: {}",
        *trispadsmitnieki.lock().unwrap());
}
