fn laenger<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let hund = String::from("Option");
    let maedchen = String::from("Laura");
    let gewinner = laenger(&hund, &maedchen);
    println!("Der längere Name ist {gewinner}.");
}
