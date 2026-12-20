use std::thread;

fn main() {
    let cepumi: Vec<u32> = vec![3, 1, 4];
    let skaititajs = thread::spawn(|| cepumi.len());
    println!("{} bļodas", skaititajs.join().unwrap());
}
