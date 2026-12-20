use std::thread;

fn ist_primzahl(n: u32) -> bool {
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
    let mut jaeger = Vec::new();
    for teil in 0..4 {
        jaeger.push(thread::spawn(move || {
            let mut gefunden = 0;
            let erster = teil * 1000 + 1;
            let letzter = (teil + 1) * 1000;
            for n in erster..=letzter {
                if ist_primzahl(n) {
                    gefunden += 1;
                }
            }
            gefunden
        }));
    }
    let mut gesamt = 0;
    let mut teil = 1;
    for h in jaeger {
        let gefunden = h.join().unwrap();
        println!(
            "Jäger {teil}: {gefunden} Primzahlen"
        );
        gesamt += gefunden;
        teil += 1;
    }
    println!("Primzahlen von 1 bis 4000: {gesamt}");
}
