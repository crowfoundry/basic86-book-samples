// MISSIONE: I passi di Collatz
// PUNTI: 20
// LIBRO: 35
// OBIETTIVO: Conta i passi per arrivare a 1: i numeri pari si dimezzano, quelli
// dispari diventano 3 x n + 1. Stampa i passi per 6 e per 27.
// ATTESO:
// Da 6 servono 8 passi
// Da 27 servono 111 passi
// FINE
fn passi(inizio: u64) -> u64 {
    let n = inizio;
    // TODO: cicla finché n non diventa 1, contando i passi.
    n - inizio
}

fn main() {
    println!("Da 6 servono {} passi", passi(6));
}
