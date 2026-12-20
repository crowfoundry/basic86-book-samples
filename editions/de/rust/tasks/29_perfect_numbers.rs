// AUFGABE: Vollkommene Zahlen, aber schnell
// PUNKTE: 30
// BUCH: 22
// ZIEL: Finde alle vollkommenen Zahlen unter 10000. Wer jeden möglichen Teiler
// prüft, dem geht der Treibstoff aus: Teiler kommen paarweise, also prüf
// nur, solange d * d <= n ist.
// ERWARTET:
// 6 ist vollkommen
// 28 ist vollkommen
// 496 ist vollkommen
// 8128 ist vollkommen
// ENDE
fn teilersumme(n: u32) -> u32 {
    let mut summe = 0;
    for d in 1..n {
        if n % d == 0 {
            summe += d;
        }
    }
    summe
}

fn main() {
    // Das funktioniert, ist aber zu langsam für den ZM-801. Mach teilersumme schneller.
    for n in 2..10000 {
        if teilersumme(n) == n {
            println!("{n} ist vollkommen");
        }
    }
}
