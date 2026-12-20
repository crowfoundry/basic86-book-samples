use std::thread;

fn main() {
    let galletas: Vec<u32> = vec![3, 1, 4];
    let contador = thread::spawn(|| galletas.len());
    println!("{} comederos", contador.join().unwrap());
}
