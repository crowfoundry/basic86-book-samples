// MISSIONE: Il tabellone
// PUNTI: 20
// LIBRO: 29
// OBIETTIVO: Scrivi totale(), migliore() e conta_sopra() in modo che ognuna prenda
// in prestito i punteggi con & invece di prenderseli. Stampa il totale,
// il migliore, quanti sono sopra 60 e sopra 65, e alla fine quanti
// punteggi sono conservati.
// ATTESO:
// Totale: 431
// Migliore: 72
// Sopra 60: 4
// Sopra 65: 3
// Punteggi conservati: 7
// FINE
fn totale(punteggi: &Vec<u32>) -> u32 {
    let mut somma = 0;
    for s in punteggi {
        somma += *s;
    }
    somma
}

// TODO: migliore(punteggi) e conta_sopra(punteggi, limite), tutte e due in prestito.

fn main() {
    let punteggi: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Totale: {}", totale(&punteggi));
    println!("Punteggi conservati: {}", punteggi.len());
}
