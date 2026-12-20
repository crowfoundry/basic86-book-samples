// AUFGABE: Die kaputte Treppe
// PUNKTE: 20
// BUCH: 18
// ZIEL: Steig mit loop 20 Stufen hoch, immer drei auf einmal. Stufe 9 ist
// kaputt: Überspring sie mit continue. Hör oben mit break auf und zähl
// die Sprünge.
// ERWARTET:
// Sprung 1: Stufe 3
// Sprung 2: Stufe 6
// Stufe 9 ist kaputt, weiter!
// Sprung 3: Stufe 12
// Sprung 4: Stufe 15
// Sprung 5: Stufe 18
// Ganz oben auf Stufe 21
// 6 Sprünge
// ENDE
fn main() {
    let hoechster = 20;
    let mut schritt = 0;
    loop {
        schritt += 3;
        // TODO: Stufe 9 überspringen, Sprünge zählen, oben aufhören.
        if schritt >= hoechster {
            break;
        }
    }
    println!("{schritt}");
}
