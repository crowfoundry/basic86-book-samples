fn langre<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let hund = String::from("Option");
    let flicka = String::from("Laura");
    let vinnare = langre(&hund, &flicka);
    println!("Det längre namnet är {vinnare}.");
}
