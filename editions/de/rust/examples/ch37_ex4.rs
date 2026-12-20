use std::thread;

fn main() {
    let mut griffe = Vec::new();
    for teil in 0..4 {
        let griff = thread::spawn(move || {
            let erster = teil * 2500 + 1;
            let mut summe: u64 = 0;
            for n in erster..=erster + 2499 {
                summe += n;
            }
            summe
        });
        griffe.push(griff);
    }
    let mut gesamt = 0;
    for h in griffe {
        gesamt += h.join().unwrap();
    }
    println!("Vier Threads sagen: {gesamt}");
}
