use std::thread;

fn main() {
    let mut handles = Vec::new();
    for part in 0..4 {
        let handle = thread::spawn(move || {
            let first = part * 2500 + 1;
            let mut sum: u64 = 0;
            for n in first..=first + 2499 {
                sum += n;
            }
            sum
        });
        handles.push(handle);
    }
    let mut total = 0;
    for h in handles {
        total += h.join().unwrap();
    }
    println!("Four threads say: {total}");
}
