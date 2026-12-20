use std::io;

fn piu_caro(prezzi: &Vec<u32>) -> Option<u32> {
    if prezzi.is_empty() {
        return None;
    }
    let mut massimo = prezzi[0];
    for p in prezzi {
        if *p > massimo {
            massimo = *p;
        }
    }
    Some(massimo)
}

fn main() {
    let mut prezzi: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut riga = String::new();
        io::stdin().read_line(&mut riga).unwrap();
        match riga.trim().parse::<u32>() {
            Ok(p) => prezzi.push(p),
            Err(e) => {
                let sbagliato = riga.trim();
                print!("Riga {n}: \"{sbagliato}\" ");
                println!("non è un prezzo ({e})");
            }
        }
    }
    let mut totale = 0;
    for p in &prezzi {
        totale += *p;
    }
    let conta = prezzi.len();
    println!("{conta} prezzi, totale {totale} c");
    match piu_caro(&prezzi) {
        Some(p) => println!("Il più caro: {p} c"),
        None => println!("Nessun prezzo"),
    }
}
