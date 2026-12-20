use std::thread;

fn main() {
    let galletas: Vec<u32> = vec![3, 1, 4];
    let contador = thread::spawn(move || {
        let mut total = 0;
        for g in &galletas {
            total += *g;
        }
        total
    });
    println!("{} galletas", contador.join().unwrap());
}
