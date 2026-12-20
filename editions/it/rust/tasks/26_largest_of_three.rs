// MISSIONE: Il più grande dei tre
// PUNTI: 10
// LIBRO: 22
// OBIETTIVO: Scrivi massimo(a, b, c) che restituisce il più grande di tre numeri, e
// stampalo per i tre esempi.
// ATTESO:
// 9
// -2
// 7
// FINE
fn massimo(a: i32, b: i32, c: i32) -> i32 {
    // TODO: confronta tutti e tre.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", massimo(3, 9, 4));
}
