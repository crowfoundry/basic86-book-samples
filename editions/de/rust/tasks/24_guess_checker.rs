// AUFGABE: Der Rateprüfer
// PUNKTE: 10
// BUCH: 21
// ZIEL: Die Geheimzahl ist 43. Prüf die Versuche 50, 25, 37, 44 und 43 und sag
// jeweils zu niedrig, zu hoch oder richtig.
// ERWARTET:
// 50: zu hoch
// 25: zu niedrig
// 37: zu niedrig
// 44: zu hoch
// 43: richtig!
// ENDE
fn pruefen(versuch: i32, geheimzahl: i32) {
    // TODO: drei Antworten, nicht nur eine.
    println!("{versuch}: {}", versuch == geheimzahl);
}

fn main() {
    let geheimzahl = 43;
    pruefen(50, geheimzahl);
}
