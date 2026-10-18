use std::thread;

fn main() {
    let biscuits: Vec<u32> = vec![3, 1, 4];
    let counter = thread::spawn(move || {
        let mut total = 0;
        for b in &biscuits {
            total += *b;
        }
        total
    });
    println!("{} biscuits", counter.join().unwrap());
}
