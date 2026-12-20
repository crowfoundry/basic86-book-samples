use std::thread;

fn main() {
    let biscuits: Vec<u32> = vec![3, 1, 4];
    let counter = thread::spawn(|| biscuits.len());
    println!("{} bowls", counter.join().unwrap());
}
