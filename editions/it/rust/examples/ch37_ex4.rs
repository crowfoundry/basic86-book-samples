use std::thread;

fn main() {
    let mut maniglie = Vec::new();
    for parte in 0..4 {
        let maniglia = thread::spawn(move || {
            let primo = parte * 2500 + 1;
            let mut somma: u64 = 0;
            for n in primo..=primo + 2499 {
                somma += n;
            }
            somma
        });
        maniglie.push(maniglia);
    }
    let mut totale = 0;
    for h in maniglie {
        totale += h.join().unwrap();
    }
    println!("Quattro thread dicono: {totale}");
}
