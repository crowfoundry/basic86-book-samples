// MISSIONE: Il detective delle parole
// PUNTI: 20
// LIBRO: 25
// OBIETTIVO: Studia la frase un char alla volta: conta le lettere (non gli spazi),
// le vocali (a e i o u, e la O maiuscola) e le parole, e costruisci una
// String con la prima lettera di ogni parola.
// ATTESO:
// Testo: Option rincorre il postino ogni sabato
// Lettere: 33
// Vocali: 15
// Parole: 6
// Iniziali: Oripos
// FINE
fn main() {
    let testo = String::from("Option rincorre il postino ogni sabato");
    let mut lettere = 0;
    for c in testo.chars() {
        if c != ' ' {
            lettere += 1;
        }
    }
    println!("Testo: {testo}");
    println!("Lettere: {lettere}");
    // TODO: le vocali, le parole e la String delle iniziali.
}
