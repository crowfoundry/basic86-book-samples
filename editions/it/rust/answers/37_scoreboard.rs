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

fn conta_sopra(
    punteggi: &Vec<u32>,
    limite: u32,
) -> u32 {
    let mut conta = 0;
    for s in punteggi {
        if *s > limite {
            conta += 1;
        }
    }
    conta
}

fn main() {
    let punteggi: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    println!("Totale: {}", totale(&punteggi));
    println!("Migliore: {}", migliore(&punteggi));
    println!("Sopra 60: {}",
        conta_sopra(&punteggi, 60));
    println!("Sopra 65: {}",
        conta_sopra(&punteggi, 65));
    println!("Punteggi conservati: {}",
        punteggi.len());
}
