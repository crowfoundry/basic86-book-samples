fn piu_lungo<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let cane = String::from("Option");
    let ragazza = String::from("Laura");
    let vincitore = piu_lungo(&cane, &ragazza);
    println!("Il nome più lungo è {vincitore}.");
}
