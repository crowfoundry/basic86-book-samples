use std::thread;

fn main() {
    let pirma_puse = thread::spawn(move || {
        let mut summa: u64 = 0;
        for n in 1..=5000 {
            summa += n;
        }
        summa
    });
    let otra_puse = thread::spawn(move || {
        let mut summa: u64 = 0;
        for n in 5001..=10000 {
            summa += n;
        }
        summa
    });
    let a = pirma_puse.join().unwrap();
    let b = otra_puse.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
