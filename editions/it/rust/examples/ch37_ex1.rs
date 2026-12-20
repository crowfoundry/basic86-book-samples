use std::thread;

fn main() {
    let prima_meta = thread::spawn(move || {
        let mut somma: u64 = 0;
        for n in 1..=5000 {
            somma += n;
        }
        somma
    });
    let seconda_meta = thread::spawn(move || {
        let mut somma: u64 = 0;
        for n in 5001..=10000 {
            somma += n;
        }
        somma
    });
    let a = prima_meta.join().unwrap();
    let b = seconda_meta.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
