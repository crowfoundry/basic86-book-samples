use std::thread;

fn main() {
    let mut asas = Vec::new();
    for parte in 0..4 {
        let asa = thread::spawn(move || {
            let primero = parte * 2500 + 1;
            let mut suma: u64 = 0;
            for n in primero..=primero + 2499 {
                suma += n;
            }
            suma
        });
        asas.push(asa);
    }
    let mut total = 0;
    for h in asas {
        total += h.join().unwrap();
    }
    println!("Cuatro hilos dicen: {total}");
}
