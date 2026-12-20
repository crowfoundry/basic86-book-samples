use std::thread;

fn main() {
    let kekse: Vec<u32> = vec![3, 1, 4];
    let zaehler = thread::spawn(move || {
        let mut gesamt = 0;
        for b in &kekse {
            gesamt += *b;
        }
        gesamt
    });
    println!("{} Kekse", zaehler.join().unwrap());
}
