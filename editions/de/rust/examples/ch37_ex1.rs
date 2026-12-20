use std::thread;

fn main() {
    let erste_haelfte = thread::spawn(move || {
        let mut summe: u64 = 0;
        for n in 1..=5000 {
            summe += n;
        }
        summe
    });
    let zweite_haelfte = thread::spawn(move || {
        let mut summe: u64 = 0;
        for n in 5001..=10000 {
            summe += n;
        }
        summe
    });
    let a = erste_haelfte.join().unwrap();
    let b = zweite_haelfte.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
