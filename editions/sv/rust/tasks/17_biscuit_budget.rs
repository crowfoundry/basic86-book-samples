// UPPGIFT: Kexbudgeten
// POÄNG: 10
// BOK: 17
// MÅL: Option har 10 kex och äter 3 om dagen. Skriv ut hur många som är kvar
// efter varje dag så länge det räcker till en hel dag, och sedan
// helgraden.
// FÖRVÄNTAT:
// Dag 1: 7 kvar
// Dag 2: 4 kvar
// Dag 3: 1 kvar
// Option har 1 kex kvar till helgen.
// SLUT
fn main() {
    let mut kex = 10;
    let per_dag = 3;
    // TODO: upprepa så länge det finns kex nog för en dag.
    kex -= per_dag;
    println!("Dag 1: {kex} kvar");
}
