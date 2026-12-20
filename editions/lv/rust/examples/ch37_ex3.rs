use std::thread;

fn main() {
    let cepumi: Vec<u32> = vec![3, 1, 4];
    let skaititajs = thread::spawn(move || {
        let mut kopa = 0;
        for b in &cepumi {
            kopa += *b;
        }
        kopa
    });
    println!("{} cepumi", skaititajs.join().unwrap());
}
