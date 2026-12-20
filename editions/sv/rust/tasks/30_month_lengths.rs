// UPPGIFT: Månadernas längd
// POÄNG: 15
// BOK: 23
// MÅL: Skriv ut hur många dagar varje månad har (inget skottår) med en enda
// match, där | samlar månaderna som är lika långa, och sedan hela årets
// summa.
// FÖRVÄNTAT:
// Månad 1: 31 dagar
// Månad 2: 28 dagar
// Månad 3: 31 dagar
// Månad 4: 30 dagar
// Månad 5: 31 dagar
// Månad 6: 30 dagar
// Månad 7: 31 dagar
// Månad 8: 31 dagar
// Månad 9: 30 dagar
// Månad 10: 31 dagar
// Månad 11: 30 dagar
// Månad 12: 31 dagar
// Ett år: 365 dagar
// SLUT
fn main() {
    for manad in 1..=12 {
        let dagar = 31; // TODO: en match bestämmer dagarna.
        println!("Månad {manad}: {dagar} dagar");
    }
    // TODO: lägg ihop hela året.
}
