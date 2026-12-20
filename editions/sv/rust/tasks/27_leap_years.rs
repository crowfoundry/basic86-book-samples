// UPPGIFT: Skottår
// POÄNG: 15
// BOK: 22
// MÅL: Skriv ut alla skottår från 1984 till 2028 på en rad, och sedan hur
// många de var. Ett år är skottår om det är delbart med 4 men inte med
// 100, eller om det är delbart med 400.
// FÖRVÄNTAT:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
// 12 skottår
// SLUT
fn ar_skottar(ar: i32) -> bool {
    // TODO: använd hela regeln.
    ar % 4 == 0
}

fn main() {
    println!("{}", ar_skottar(2000));
}
