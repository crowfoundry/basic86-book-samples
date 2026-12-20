struct Concorrente {
    nome: String,
    punteggi: Vec<u32>,
}

fn totale(concorrente: &Concorrente) -> u32 {
    let mut somma = 0;
    for s in &concorrente.punteggi {
        somma += *s;
    }
    somma
}

fn piu_veloce<'a>(
    a: &'a Concorrente,
    b: &'a Concorrente,
) -> &'a Concorrente {
    if totale(a) >= totale(b) { a } else { b }
}

fn main() {
    let lina = Concorrente {
        nome: String::from("Lina"),
        punteggi: vec![41, 47, 52],
    };
    let gus = Concorrente {
        nome: String::from("Gus"),
        punteggi: vec![50, 44, 49],
    };
    let pia = Concorrente {
        nome: String::from("Pia"),
        punteggi: vec![38, 55, 51],
    };
    let benny = Concorrente {
        nome: String::from("Benny"),
        punteggi: vec![60, 30, 45],
    };
    let primo = piu_veloce(&lina, &gus);
    let secondo = piu_veloce(&pia, &benny);
    println!("Semifinale 1: {} ({})",
        primo.nome, totale(primo));
    println!("Semifinale 2: {} ({})",
        secondo.nome, totale(secondo));
    let campione = piu_veloce(primo, secondo);
    println!("Vince la finale: {} con {} parole",
        campione.nome, totale(campione));
}
