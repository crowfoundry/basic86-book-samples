// AUFGABE: Das Primzahlsieb
// PUNKTE: 30
// BUCH: 24
// ZIEL: Fang mit 101 Werten true an. Streich für jedes n ab 2, solange n * n
// <= 100, das noch true ist, n*n, n*n+n, n*n+2n ... durch (mach sie
// false). Gib die Zahlen aus, die noch true sind, und dann, wie viele es
// sind.
// ERWARTET:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
// 25 Primzahlen bis 100
// ENDE
fn main() {
    let mut ist_primzahl = [true; 101];
    ist_primzahl[0] = false;
    ist_primzahl[1] = false;
    // Streicht nur die Vielfachen von 2. TODO: Mach das für jedes n.
    let mut m = 4;
    while m <= 100 {
        ist_primzahl[m] = false;
        m += 2;
    }
    for i in 0..ist_primzahl.len() {
        if ist_primzahl[i] {
            print!("{i} ");
        }
    }
    println!();
}
