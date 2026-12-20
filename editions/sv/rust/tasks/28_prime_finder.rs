// UPPGIFT: Primtalsletaren
// POÄNG: 20
// BOK: 22
// MÅL: Skriv ut alla primtal från 1 till 50 på en rad. Ett primtal är bara
// delbart med 1 och sig självt.
// FÖRVÄNTAT:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
// SLUT
fn ar_primtal(n: u32) -> bool {
    // TODO: prova delare från 2 så länge d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if ar_primtal(n) {
            print!("{n} ");
        }
    }
    println!();
}
