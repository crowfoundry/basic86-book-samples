struct Conto {
    titolare: String,
    saldo: i32,
    storico: Vec<i32>,
}

fn applica(conto: Conto, variazione: i32) -> Conto {
    let mut scheda = conto;
    scheda.saldo += variazione;
    scheda.storico.push(variazione);
    scheda
}

fn main() {
    let mut conto = Conto {
        titolare: String::from("Oskar"),
        saldo: 500,
        storico: Vec::new(),
    };
    conto = applica(conto, 200);
    conto = applica(conto, -150);
    conto = applica(conto, -80);
    conto = applica(conto, 200);
    conto = applica(conto, -320);

    println!("Conto di {}, partito da 500 c",
        conto.titolare);
    let mut speso = 0;
    let mut massimo = 0;
    for i in 0..conto.storico.len() {
        let variazione = conto.storico[i];
        if variazione >= 0 {
            println!("{}. entrata {} c",
                i + 1, variazione);
        } else {
            println!("{}. uscita  {} c",
                i + 1, -variazione);
            speso -= variazione;
            if -variazione > massimo {
                massimo = -variazione;
            }
        }
    }
    println!(
        "Speso: {speso} c, spesa maggiore: {massimo} c"
    );
    println!("Saldo: {} c", conto.saldo);
}
