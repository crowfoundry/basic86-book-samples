// AUFGABE: Die größte von drei Zahlen
// PUNKTE: 10
// BUCH: 22
// ZIEL: Schreib groesster(a, b, c), das die größte von drei Zahlen zurückgibt,
// und gib sie für die drei Beispiele aus.
// ERWARTET:
// 9
// -2
// 7
// ENDE
fn groesster(a: i32, b: i32, c: i32) -> i32 {
    // TODO: alle drei vergleichen.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", groesster(3, 9, 4));
}
