// UPPGIFT: Störst av tre
// POÄNG: 10
// BOK: 22
// MÅL: Skriv storst(a, b, c) som lämnar tillbaka det största av tre tal, och
// skriv ut det för de tre exemplen.
// FÖRVÄNTAT:
// 9
// -2
// 7
// SLUT
fn storst(a: i32, b: i32, c: i32) -> i32 {
    // TODO: jämför alla tre.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", storst(3, 9, 4));
}
