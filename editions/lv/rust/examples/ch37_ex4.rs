use std::thread;

fn main() {
    let mut rokturi = Vec::new();
    for dala in 0..4 {
        let rokturis = thread::spawn(move || {
            let pirmais = dala * 2500 + 1;
            let mut summa: u64 = 0;
            for n in pirmais..=pirmais + 2499 {
                summa += n;
            }
            summa
        });
        rokturi.push(rokturis);
    }
    let mut kopa = 0;
    for h in rokturi {
        kopa += h.join().unwrap();
    }
    println!("Četri pavedieni saka: {kopa}");
}
