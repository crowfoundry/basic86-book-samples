// AUFGABE: Der Überlauf-Detektiv
// PUNKTE: 15
// BUCH: 34
// ZIEL: Dieses Programm gerät in Panik: 15! passt nicht in einen i32. Such den
// richtigen Typ, damit beide Zeilen ausgegeben werden.
// ERWARTET:
// 10! = 3628800
// 15! = 1307674368000
// ENDE
fn fakultaet(n: i32) -> i32 {
    let mut ergebnis = 1;
    for i in 1..=n {
        ergebnis *= i;
    }
    ergebnis
}

fn main() {
    println!("10! = {}", fakultaet(10));
    println!("15! = {}", fakultaet(15));
}
