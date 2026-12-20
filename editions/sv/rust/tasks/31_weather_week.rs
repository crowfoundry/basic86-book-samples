// UPPGIFT: En vecka med väder
// POÄNG: 25
// BOK: 24
// MÅL: Hitta den kallaste och den varmaste dagen (som dagnummer, med början
// på 1), medeltemperaturen i hela grader, och lista alla dagar som är
// varmare än medel på en rad.
// FÖRVÄNTAT:
// Kallast: dag 2 med -1 grader
// Varmast: dag 6 med 11 grader
// Medel: 4 grader
// Varmare än medel: dag 3 dag 4 dag 5 dag 6
// SLUT
fn main() {
    let temperaturer = [3, -1, 5, 8, 6, 11, 2];
    let mut summa = 0;
    for i in 0..temperaturer.len() {
        summa += temperaturer[i];
    }
    println!("Summa: {summa}");
    // TODO: kallast, varmast, medel och de varmare dagarna.
}
