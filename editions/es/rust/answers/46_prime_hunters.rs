use std::thread;

fn es_primo(n: u32) -> bool {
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
    let mut cazadores = Vec::new();
    for parte in 0..4 {
        cazadores.push(thread::spawn(move || {
            let mut encontrados = 0;
            let primero = parte * 1000 + 1;
            let ultimo = (parte + 1) * 1000;
            for n in primero..=ultimo {
                if es_primo(n) {
                    encontrados += 1;
                }
            }
            encontrados
        }));
    }
    let mut total = 0;
    let mut parte = 1;
    for h in cazadores {
        let encontrados = h.join().unwrap();
        println!(
            "Cazador {parte}: {encontrados} primos"
        );
        total += encontrados;
        parte += 1;
    }
    println!("Primos del 1 al 4000: {total}");
}
