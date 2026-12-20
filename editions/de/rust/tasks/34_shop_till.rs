// AUFGABE: Die Ladenkasse
// PUNKTE: 25
// BUCH: 26
// ZIEL: Die erste Zeile der Eingabe sagt, wie viele Preise folgen. Lies jeden
// Preis, gib jeden Artikel aus, dann die Summe, den teuersten Artikel
// und den Durchschnitt (in ganzen Cent). TESTEN bringt seine eigenen
// fünf Preise mit.
// EINGABE:
// 5
// 120
// 85
// 240
// 60
// 99
// ENDE
// ERWARTET:
// Artikel 1: 120 c
// Artikel 2: 85 c
// Artikel 3: 240 c
// Artikel 4: 60 c
// Artikel 5: 99 c
// Gesamt: 604 c
// Am teuersten: 240 c
// Durchschnitt: 120 c
// ENDE
use std::io;

fn main() {
    let mut zeile = String::new();
    io::stdin().read_line(&mut zeile).unwrap();
    let anzahl: u32 = zeile.trim().parse().unwrap();
    println!("{anzahl} Artikel");
    // TODO: anzahl Preise lesen, einen pro Zeile, und zusammenzählen.
}
