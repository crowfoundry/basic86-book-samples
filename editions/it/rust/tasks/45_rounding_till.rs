// MISSIONE: La cassa che arrotonda
// PUNTI: 15
// LIBRO: 36
// OBIETTIVO: La panetteria non ha monete da 1 e 2 centesimi, quindi la sua cassa
// arrotonda ogni totale ai 5 centesimi più vicini. Finisci arrotonda5()
// e somma quanto è stato pagato per tutti e quattro i cestini.
// ATTESO:
// 118 c -> paghi 120 c
// 241 c -> paghi 240 c
// 99 c -> paghi 100 c
// 300 c -> paghi 300 c
// Pagato oggi: 760 c
// FINE
fn arrotonda5(centesimi: u32) -> u32 {
    // TODO: arrotonda ai 5 centesimi più vicini (2 va giù, 3 va su).
    centesimi
}

fn main() {
    let cestini: [u32; 4] = [118, 241, 99, 300];
    for totale in cestini {
        let da_pagare = arrotonda5(totale);
        println!("{totale} c -> paghi {da_pagare} c");
    }
    // TODO: somma quanto è stato pagato e stampa l'ultima riga.
}
