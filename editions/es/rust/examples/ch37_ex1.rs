use std::thread;

fn main() {
    let primera_mitad = thread::spawn(move || {
        let mut suma: u64 = 0;
        for n in 1..=5000 {
            suma += n;
        }
        suma
    });
    let segunda_mitad = thread::spawn(move || {
        let mut suma: u64 = 0;
        for n in 5001..=10000 {
            suma += n;
        }
        suma
    });
    let a = primera_mitad.join().unwrap();
    let b = segunda_mitad.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
