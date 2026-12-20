// AUFGABE: Collatz-Schritte
// PUNKTE: 20
// BUCH: 35
// ZIEL: Zähl die Schritte, bis die 1 erreicht ist: Gerade Zahlen werden
// halbiert, ungerade werden zu 3 x n + 1. Gib die Schritte für 6 und für
// 27 aus.
// ERWARTET:
// 6 braucht 8 Schritte
// 27 braucht 111 Schritte
// ENDE
fn schritte(anfang: u64) -> u64 {
    let n = anfang;
    // TODO: Schleife, bis n gleich 1 ist, und die Schritte zählen.
    n - anfang
}

fn main() {
    println!("6 braucht {} Schritte", schritte(6));
}
