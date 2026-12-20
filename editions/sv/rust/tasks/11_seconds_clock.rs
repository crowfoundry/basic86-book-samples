// UPPGIFT: Sekundklockan
// POÄNG: 20
// BOK: 12
// MÅL: Gör om 100000 sekunder till dygn, timmar, minuter och sekunder med
// bara / och %.
// FÖRVÄNTAT:
// 100000 sekunder är
// 1 dygn, 3 h, 46 min och 40 s
// SLUT
fn main() {
    let totalt = 100000;
    let dagar = totalt / 86400;
    // TODO: timmarna, minuterna och sekunderna som blir över.
    println!("{totalt} sekunder är");
    println!("{dagar} dygn");
}
