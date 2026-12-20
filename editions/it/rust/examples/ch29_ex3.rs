fn totale(punteggi: &Vec<u32>) -> u32 {
    let mut somma = 0;
    for s in punteggi {
        somma += *s;
    }
    somma
}

fn migliore(punteggi: &Vec<u32>) -> u32 {
    let mut massimo = 0;
    for s in punteggi {
        if *s > massimo {
            massimo = *s;
        }
    }
    massimo
}

fn main() {
    let punteggi: Vec<u32> = vec![41, 47, 52, 38];
    println!("Totale: {}", totale(&punteggi));
    println!("Migliore: {}", migliore(&punteggi));
    println!("Gare fatte: {}", punteggi.len());
}
