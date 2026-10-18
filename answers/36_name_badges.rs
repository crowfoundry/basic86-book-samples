fn badge(name: String) -> String {
    let mut card = String::from("*** ");
    card.push_str(&name);
    card.push_str(" ***");
    card
}

fn main() {
    let first = String::from("Laura");
    let second = String::from("Oskar");
    let card1 = badge(first.clone());
    let card2 = badge(second);
    println!("{card1}");
    println!("{card2}");
    println!("Laura's name is still here: {first}");
    let keeper = card2;
    println!("Kept by the club: {keeper}");
}
