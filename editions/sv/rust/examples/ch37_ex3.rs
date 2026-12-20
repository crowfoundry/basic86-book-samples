use std::thread;

fn main() {
    let kex: Vec<u32> = vec![3, 1, 4];
    let raknare = thread::spawn(move || {
        let mut totalt = 0;
        for b in &kex {
            totalt += *b;
        }
        totalt
    });
    println!("{} kex", raknare.join().unwrap());
}
