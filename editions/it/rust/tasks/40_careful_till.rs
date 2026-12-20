// MISSIONE: La cassa prudente
// PUNTI: 30
// LIBRO: 32
// OBIETTIVO: Leggi sei righe. Trasforma ognuna con parse::<u32>() e usa match:
// aggiungi i prezzi buoni a un Vec e segnala le righe sbagliate con il
// loro motivo. Poi stampa quanti sono e il totale, e il prezzo più caro
// da una funzione che restituisce Option<u32>. VERIFICA porta il suo
// input.
// INPUT:
// 120
// 8O
// 240
//
// -5
// 99
// FINE
// ATTESO:
// Riga 2: "8O" non è un prezzo (invalid digit found in string)
// Riga 4: "" non è un prezzo (cannot parse integer from empty string)
// Riga 5: "-5" non è un prezzo (invalid digit found in string)
// 3 prezzi, totale 459 c
// Il più caro: 240 c
// FINE
use std::io;

// TODO: fn piu_caro(prezzi: &Vec<u32>) -> Option<u32>

fn main() {
    let mut prezzi: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut riga = String::new();
        io::stdin().read_line(&mut riga).unwrap();
        let p: u32 = riga.trim().parse().unwrap(); // TODO: match al posto di unwrap
        println!("Riga {n}: {p}");
        prezzi.push(p);
    }
    println!("{} prezzi", prezzi.len());
}
