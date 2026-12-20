// UPPGIFT: Perfekta tal, snabbt
// POÄNG: 30
// BOK: 22
// MÅL: Hitta alla perfekta tal under 10000. Att prova varje delare gör att
// bränslet tar slut: delare kommer i par, så testa bara så länge d * d
// <= n.
// FÖRVÄNTAT:
// 6 är perfekt
// 28 är perfekt
// 496 är perfekt
// 8128 är perfekt
// SLUT
fn delarsumma(n: u32) -> u32 {
    let mut summa = 0;
    for d in 1..n {
        if n % d == 0 {
            summa += d;
        }
    }
    summa
}

fn main() {
    // Det här fungerar, men för långsamt för ZM-801. Gör delarsumma snabbare.
    for n in 2..10000 {
        if delarsumma(n) == n {
            println!("{n} är perfekt");
        }
    }
}
