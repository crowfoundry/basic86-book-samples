// AUFGABE: Der Tick-Tack-Zähler
// PUNKTE: 15
// BUCH: 19
// ZIEL: Zähl von 1 bis 15. Bei Vielfachen von 3 kommt tick, bei Vielfachen von
// 5 tack und bei Vielfachen von beiden tick-tack.
// ERWARTET:
// 1
// 2
// tick
// 4
// tack
// tick
// 7
// 8
// tick
// tack
// 11
// tick
// 13
// 14
// tick-tack
// ENDE
fn main() {
    for n in 1..=15 {
        // TODO: Entscheide zwischen tick, tack, tick-tack und der Zahl.
        println!("{n}");
    }
}
