// AUFGABE: Die Sekundenuhr
// PUNKTE: 20
// BUCH: 12
// ZIEL: Rechne 100000 Sekunden in Tage, Stunden, Minuten und Sekunden um, nur
// mit / und %.
// ERWARTET:
// 100000 Sekunden sind
// Tage: 1, Std.: 3, Min.: 46, Sek.: 40
// ENDE
fn main() {
    let gesamt = 100000;
    let tage = gesamt / 86400;
    // TODO: die übrigen Stunden, Minuten und Sekunden.
    println!("{gesamt} Sekunden sind");
    println!("Tage: {tage}");
}
