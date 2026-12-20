// AUFGABE: Eintrittspreise
// PUNKTE: 15
// BUCH: 15
// ZIEL: Unter 4 Jahren ist es gratis, unter 16 kostet es 250 c, ab 65 kostet
// es 300 c, alle anderen zahlen 500 c. Benutze if als Wert für das Alter
// 9 und 70.
// ERWARTET:
// Alter 9: 250 c
// Alter 70: 300 c
// ENDE
fn main() {
    let alter = 9;
    let preis = if alter < 16 { 250 } else { 500 };
    println!("Alter {alter}: {preis} c");
    // TODO: alle vier Preise, dann auch für das Alter 70.
}
