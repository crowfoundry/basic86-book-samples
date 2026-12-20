use std::thread;

fn main() {
    let premiere_moitie = thread::spawn(move || {
        let mut somme: u64 = 0;
        for n in 1..=5000 {
            somme += n;
        }
        somme
    });
    let deuxieme_moitie = thread::spawn(move || {
        let mut somme: u64 = 0;
        for n in 5001..=10000 {
            somme += n;
        }
        somme
    });
    let a = premiere_moitie.join().unwrap();
    let b = deuxieme_moitie.join().unwrap();
    println!("{a} + {b} = {}", a + b);
}
