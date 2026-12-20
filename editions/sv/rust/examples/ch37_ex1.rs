use std::thread;

fn main() {
    let forsta_halvan = thread::spawn(move || {
        let mut summa: u64 = 0;
        for n in 1..=5000 {
            summa += n;
        }
        summa
    });
    let andra_halvan = thread::spawn(move || {
        let mut summa: u64 = 0;
        for n in 5001..=10000 {
            summa += n;
        }
        summa
    });
    let a = forsta_halvan.join().unwrap();
    let b = andra_halvan.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
