use std::thread;

fn main() {
    let biscotti: Vec<u32> = vec![3, 1, 4];
    let contatore = thread::spawn(|| biscotti.len());
    println!("{} ciotole", contatore.join().unwrap());
}
