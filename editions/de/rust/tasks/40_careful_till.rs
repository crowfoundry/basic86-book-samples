// AUFGABE: Die vorsichtige Kasse
// PUNKTE: 30
// BUCH: 32
// ZIEL: Lies sechs Zeilen. Wandle jede mit parse::<u32>() um und nimm match:
// Die guten Preise kommen in einen Vec, die schlechten Zeilen meldest du
// mit ihrem Grund. Gib dann die Anzahl und die Summe aus, und den
// teuersten Preis aus einer Funktion, die Option<u32> zurückgibt. TESTEN
// bringt seine eigene Eingabe mit.
// EINGABE:
// 120
// 8O
// 240
//
// -5
// 99
// ENDE
// ERWARTET:
// Zeile 2: "8O" ist kein Preis (invalid digit found in string)
// Zeile 4: "" ist kein Preis (cannot parse integer from empty string)
// Zeile 5: "-5" ist kein Preis (invalid digit found in string)
// 3 Preise, gesamt 459 c
// Am teuersten: 240 c
// ENDE
use std::io;

// TODO: fn teuerster(preise: &Vec<u32>) -> Option<u32>

fn main() {
    let mut preise: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut zeile = String::new();
        io::stdin().read_line(&mut zeile).unwrap();
        let p: u32 = zeile.trim().parse().unwrap(); // TODO: match statt unwrap
        println!("Zeile {n}: {p}");
        preise.push(p);
    }
    println!("{} Preise", preise.len());
}
