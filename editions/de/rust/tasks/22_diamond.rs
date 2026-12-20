// AUFGABE: Die Raute
// PUNKTE: 25
// BUCH: 20
// ZIEL: Zeichne eine Raute aus Sternen, oben 4 Reihen hoch und unten 3, mit
// Leerzeichen vor den Sternen.
// ERWARTET:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// ENDE
fn main() {
    let groesse = 4;
    for reihe in 1..=groesse {
        // TODO: zuerst Leerzeichen, dann 2 * reihe - 1 Sterne.
        for _ in 0..reihe {
            print!("*");
        }
        println!();
    }
}
