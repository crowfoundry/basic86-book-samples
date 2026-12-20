// MISSIONE: Il conto della paghetta
// PUNTI: 25
// LIBRO: 27
// OBIETTIVO: Applica le cinque variazioni con applica(), poi stampa un estratto
// conto: ogni variazione come entrata o uscita, il totale speso, la
// spesa maggiore e il saldo.
// ATTESO:
// Conto di Oskar, partito da 500 c
// 1. entrata 200 c
// 2. uscita  150 c
// 3. uscita  80 c
// 4. entrata 200 c
// 5. uscita  320 c
// Speso: 550 c, spesa maggiore: 320 c
// Saldo: 350 c
// FINE
struct Conto {
    titolare: String,
    saldo: i32,
    storico: Vec<i32>,
}

fn applica(conto: Conto, variazione: i32) -> Conto {
    let mut scheda = conto;
    scheda.saldo += variazione;
    // TODO: ricorda la variazione nello storico.
    scheda
}

fn main() {
    let mut conto = Conto {
        titolare: String::from("Oskar"),
        saldo: 500,
        storico: Vec::new(),
    };
    conto = applica(conto, 200);
    // TODO: poi -150, -80, 200 e -320, e l'estratto conto.
    println!("Conto di {}, partito da 500 c", conto.titolare);
    println!("Saldo: {} c", conto.saldo);
}
