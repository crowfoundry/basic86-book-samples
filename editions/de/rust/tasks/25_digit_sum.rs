// AUFGABE: Die Quersumme
// PUNKTE: 15
// BUCH: 22
// ZIEL: Zähl die Ziffern von 1986, 2026 und 99999 zusammen. Tipp: n % 10 ist
// die letzte Ziffer, und n / 10 wirft sie weg.
// ERWARTET:
// 1986: 24
// 2026: 10
// 99999: 45
// ENDE
fn quersumme(anfang: u32) -> u32 {
    let n = anfang;
    // TODO: Schleife, solange n > 0, und jedes Mal die letzte Ziffer dazuzählen.
    n % 10
}

fn main() {
    println!("1986: {}", quersumme(1986));
}
