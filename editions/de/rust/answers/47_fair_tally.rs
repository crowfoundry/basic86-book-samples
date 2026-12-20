use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let siebener = Arc::new(Mutex::new(0));
    let dreizehner = Arc::new(Mutex::new(0));
    let mut helfer = Vec::new();
    for teil in 0..4 {
        let s = Arc::clone(&siebener);
        let t = Arc::clone(&dreizehner);
        helfer.push(thread::spawn(move || {
            let erster = teil * 500 + 1;
            let letzter = (teil + 1) * 500;
            for n in erster..=letzter {
                if n % 7 == 0 {
                    let mut gesamt = s.lock().unwrap();
                    *gesamt += n;
                }
                if n % 13 == 0 {
                    let mut gesamt = t.lock().unwrap();
                    *gesamt += n;
                }
            }
        }));
    }
    for h in helfer {
        h.join().unwrap();
    }
    println!("Alle Vielfachen von 7 ergeben {}",
        *siebener.lock().unwrap());
    println!("Alle Vielfachen von 13 ergeben {}",
        *dreizehner.lock().unwrap());
}
