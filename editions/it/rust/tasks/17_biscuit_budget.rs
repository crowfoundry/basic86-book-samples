// MISSIONE: Il bilancio dei biscotti
// PUNTI: 10
// LIBRO: 17
// OBIETTIVO: Option ha 10 biscotti e ne mangia 3 al giorno. Stampa quanti ne
// restano dopo ogni giorno, finché ce ne sono abbastanza per un giorno
// intero, poi la riga del weekend.
// ATTESO:
// Giorno 1, biscotti: 7
// Giorno 2, biscotti: 4
// Giorno 3, biscotti: 1
// Biscotti per il weekend di Option: 1
// FINE
fn main() {
    let mut biscotti = 10;
    let al_giorno = 3;
    // TODO: ripeti finché ci sono abbastanza biscotti per un giorno.
    biscotti -= al_giorno;
    println!("Giorno 1, biscotti: {biscotti}");
}
