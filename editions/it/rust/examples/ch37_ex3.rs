use std::thread;

fn main() {
    let biscotti: Vec<u32> = vec![3, 1, 4];
    let contatore = thread::spawn(move || {
        let mut totale = 0;
        for b in &biscotti {
            totale += *b;
        }
        totale
    });
    println!("{} biscotti", contatore.join().unwrap());
}
