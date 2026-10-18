use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let visitors = Arc::new(Mutex::new(0));
    let mut doors = Vec::new();
    for _ in 0..3 {
        let sheet = Arc::clone(&visitors);
        doors.push(thread::spawn(move || {
            for _ in 0..100 {
                let mut n = sheet.lock().unwrap();
                *n += 1;
            }
        }));
    }
    for d in doors {
        d.join().unwrap();
    }
    let total = *visitors.lock().unwrap();
    println!("Visitors today: {total}");
}
