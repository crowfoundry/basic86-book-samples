use std::thread;

fn e_primo(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    let mut cacciatori = Vec::new();
    for parte in 0..4 {
        cacciatori.push(thread::spawn(move || {
            let mut trovati = 0;
            let primo = parte * 1000 + 1;
            let ultimo = (parte + 1) * 1000;
            for n in primo..=ultimo {
                if e_primo(n) {
                    trovati += 1;
                }
            }
            trovati
        }));
    }
    let mut totale = 0;
    let mut parte = 1;
    for h in cacciatori {
        let trovati = h.join().unwrap();
        println!(
            "Cacciatore {parte}: {trovati} primi"
        );
        totale += trovati;
        parte += 1;
    }
    println!("Primi da 1 a 4000: {totale}");
}
