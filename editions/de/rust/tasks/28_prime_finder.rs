// AUFGABE: Der Primzahlfinder
// PUNKTE: 20
// BUCH: 22
// ZIEL: Gib alle Primzahlen von 1 bis 50 auf einer Zeile aus. Eine Primzahl
// ist nur durch 1 und durch sich selbst teilbar.
// ERWARTET:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
// ENDE
fn ist_primzahl(n: u32) -> bool {
    // TODO: Teiler ab 2 ausprobieren, solange d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if ist_primzahl(n) {
            print!("{n} ");
        }
    }
    println!();
}
