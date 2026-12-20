// UPPGIFT: Gissningskollen
// POÄNG: 10
// BOK: 21
// MÅL: Det hemliga talet är 43. Kolla gissningarna 50, 25, 37, 44 och 43 och
// säg för lågt, för högt eller rätt.
// FÖRVÄNTAT:
// 50: för högt
// 25: för lågt
// 37: för lågt
// 44: för högt
// 43: rätt!
// SLUT
fn kolla(gissning: i32, hemligt: i32) {
    // TODO: tre svar, inte ett.
    println!("{gissning}: {}", gissning == hemligt);
}

fn main() {
    let hemligt = 43;
    kolla(50, hemligt);
}
