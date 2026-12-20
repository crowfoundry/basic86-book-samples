fn plus_long<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let chien = String::from("Option");
    let fille = String::from("Laura");
    let gagnant = plus_long(&chien, &fille);
    println!("Le nom le plus long est {gagnant}.");
}
