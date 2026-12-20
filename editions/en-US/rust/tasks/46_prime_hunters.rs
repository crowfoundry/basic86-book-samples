// TASK: Prime hunters
// POINTS: 30
// BOOK: 37
// GOAL: Start four threads. Thread 1 counts the primes from 1 to 1000, thread
// 2 from 1001 to 2000, and so on. main joins them in order, prints each
// count and the total.
// EXPECT:
// Hunter 1: 168 primes
// Hunter 2: 135 primes
// Hunter 3: 127 primes
// Hunter 4: 120 primes
// Primes from 1 to 4000: 550
// END
use std::thread;

fn is_prime(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    // One thread for 1 to 1000. TODO: four threads in a Vec of handles.
    let hunter = thread::spawn(move || {
        let mut found = 0;
        for n in 1..=1000 {
            if is_prime(n) {
                found += 1;
            }
        }
        found
    });
    let found = hunter.join().unwrap();
    println!("Hunter 1: {found} primes");
}
