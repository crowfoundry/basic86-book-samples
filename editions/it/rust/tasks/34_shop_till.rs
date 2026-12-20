// MISSIONE: La cassa del negozio
// PUNTI: 25
// LIBRO: 26
// OBIETTIVO: La prima riga dell'input dice quanti prezzi seguono. Leggi ogni
// prezzo, stampa ogni articolo, poi il totale, l'articolo più caro e la
// media (in centesimi interi). VERIFICA porta i suoi cinque prezzi.
// INPUT:
// 5
// 120
// 85
// 240
// 60
// 99
// FINE
// ATTESO:
// Articolo 1: 120 c
// Articolo 2: 85 c
// Articolo 3: 240 c
// Articolo 4: 60 c
// Articolo 5: 99 c
// Totale: 604 c
// Il più caro: 240 c
// Media: 120 c
// FINE
use std::io;

fn main() {
    let mut riga = String::new();
    io::stdin().read_line(&mut riga).unwrap();
    let conta: u32 = riga.trim().parse().unwrap();
    println!("{conta} articoli");
    // TODO: leggi conta prezzi, uno per riga, e sommali.
}
