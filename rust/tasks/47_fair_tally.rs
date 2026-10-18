// TASK: Fair tally
// POINTS: 30
// BOOK: 38
// GOAL: Four threads share the numbers 1 to 2000 (500 each). Every multiple of
// 7 is added to one shared total and every multiple of 13 to another,
// both kept in Arc<Mutex<...>>. Print both totals after joining.
// EXPECT:
// Multiples of 7 add up to 285285
// Multiples of 13 add up to 153153
// END
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let sevens = Arc::new(Mutex::new(0));
    // TODO: a second total, four threads with clones, and the 13s.
    let s = Arc::clone(&sevens);
    let helper = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut total = s.lock().unwrap();
                *total += n;
            }
        }
    });
    helper.join().unwrap();
    println!("Multiples of 7 add up to {}", *sevens.lock().unwrap());
}
