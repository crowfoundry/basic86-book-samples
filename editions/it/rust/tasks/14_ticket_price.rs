// MISSIONE: Prezzi dei biglietti
// PUNTI: 15
// LIBRO: 15
// OBIETTIVO: Sotto i 4 anni si entra gratis, sotto i 16 si pagano 250 c, da 65 in
// su 300 c, tutti gli altri 500 c. Usa if come valore per le età 9 e 70.
// ATTESO:
// Età 9: 250 c
// Età 70: 300 c
// FINE
fn main() {
    let eta = 9;
    let prezzo = if eta < 16 { 250 } else { 500 };
    println!("Età {eta}: {prezzo} c");
    // TODO: tutti e quattro i prezzi, poi anche l'età 70.
}
