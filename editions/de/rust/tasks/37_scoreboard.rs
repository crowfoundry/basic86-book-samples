// AUFGABE: Die Anzeigetafel
// PUNKTE: 20
// BUCH: 29
// ZIEL: Schreib gesamt(), bester() und zaehle_ueber() so, dass sich jede die
// Wertungen mit & ausleiht, statt sie zu nehmen. Gib die Summe aus, den
// Bestwert, wie viele über 60 und über 65 liegen, und zum Schluss, wie
// viele Wertungen noch gespeichert sind.
// ERWARTET:
// Gesamt: 431
// Bestwert: 72
// Über 60: 4
// Über 65: 3
// Gespeichert: 7
// ENDE
fn gesamt(wertungen: &Vec<u32>) -> u32 {
    let mut summe = 0;
    for s in wertungen {
        summe += *s;
    }
    summe
}

// TODO: bester(wertungen) und zaehle_ueber(wertungen, grenze), beide ausleihend.

fn main() {
    let wertungen: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Gesamt: {}", gesamt(&wertungen));
    println!("Gespeichert: {}", wertungen.len());
}
