use std::thread;

fn main() {
    let first_half = thread::spawn(move || {
        let mut sum: u64 = 0;
        for n in 1..=5000 {
            sum += n;
        }
        sum
    });
    let second_half = thread::spawn(move || {
        let mut sum: u64 = 0;
        for n in 5001..=10000 {
            sum += n;
        }
        sum
    });
    let a = first_half.join().unwrap();
    let b = second_half.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
