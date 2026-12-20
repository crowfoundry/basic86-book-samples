use std::thread;

fn main() {
    let biscuits: Vec<u32> = vec![3, 1, 4];
    let compteur = thread::spawn(|| biscuits.len());
    println!("{} gamelles", compteur.join().unwrap());
}
