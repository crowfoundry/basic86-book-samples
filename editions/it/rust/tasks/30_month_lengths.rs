// MISSIONE: Trenta giorni ha novembre
// PUNTI: 15
// LIBRO: 23
// OBIETTIVO: Stampa quanti giorni ha ogni mese (anno non bisestile) usando un solo
// match con | per i mesi che hanno la stessa lunghezza, poi il totale
// dell'anno.
// ATTESO:
// Mese 1: 31 giorni
// Mese 2: 28 giorni
// Mese 3: 31 giorni
// Mese 4: 30 giorni
// Mese 5: 31 giorni
// Mese 6: 30 giorni
// Mese 7: 31 giorni
// Mese 8: 31 giorni
// Mese 9: 30 giorni
// Mese 10: 31 giorni
// Mese 11: 30 giorni
// Mese 12: 31 giorni
// Un anno: 365 giorni
// FINE
fn main() {
    for mese in 1..=12 {
        let giorni = 31; // TODO: un match decide i giorni.
        println!("Mese {mese}: {giorni} giorni");
    }
    // TODO: somma tutto l'anno.
}
