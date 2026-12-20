use std::thread;

fn main() {
    let kex: Vec<u32> = vec![3, 1, 4];
    let raknare = thread::spawn(|| kex.len());
    println!("{} skålar", raknare.join().unwrap());
}
