use std::thread;

fn main() {
    let kekse: Vec<u32> = vec![3, 1, 4];
    let zaehler = thread::spawn(|| kekse.len());
    println!("{} Näpfe", zaehler.join().unwrap());
}
