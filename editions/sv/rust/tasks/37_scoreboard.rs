// UPPGIFT: Resultattavlan
// POÄNG: 20
// BOK: 29
// MÅL: Skriv totalt(), basta() och rakna_over() så att alla lånar resultaten
// med & i stället för att ta dem. Skriv ut summan, det bästa resultatet,
// hur många som är över 60 och över 65, och till sist hur många resultat
// som finns kvar.
// FÖRVÄNTAT:
// Totalt: 431
// Bäst: 72
// Över 60: 4
// Över 65: 3
// Sparade resultat: 7
// SLUT
fn totalt(poanglista: &Vec<u32>) -> u32 {
    let mut summa = 0;
    for s in poanglista {
        summa += *s;
    }
    summa
}

// TODO: basta(poanglista) och rakna_over(poanglista, grans), båda lånar.

fn main() {
    let poanglista: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Totalt: {}", totalt(&poanglista));
    println!("Sparade resultat: {}", poanglista.len());
}
