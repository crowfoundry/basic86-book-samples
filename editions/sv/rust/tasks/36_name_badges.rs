// UPPGIFT: Namnbrickor
// POÄNG: 20
// BOK: 28
// MÅL: bricka() tar ett namn och lämnar tillbaka en namnbricka. Gör brickor
// åt Laura och Oskar, skriv ändå ut Lauras namn efteråt, och lämna sedan
// Oskars bricka till en ny ägare som heter forvarare.
// FÖRVÄNTAT:
// *** Laura ***
// *** Oskar ***
// Lauras namn finns kvar: Laura
// Klubben förvarar: *** Oskar ***
// SLUT
fn bricka(namn: String) -> String {
    let mut kort = String::from("*** ");
    kort.push_str(&namn);
    kort.push_str(" ***");
    kort
}

fn main() {
    let forsta = String::from("Laura");
    let kort1 = bricka(forsta);
    println!("{kort1}");
    // TODO: skriv ut Lauras namn här också (bricka() tog det: ge den en clone),
    // sedan Oskars bricka och dess nya ägare.
}
