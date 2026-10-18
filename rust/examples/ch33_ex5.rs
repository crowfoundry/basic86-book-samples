fn longer<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let dog = String::from("Option");
    let girl = String::from("Laura");
    let winner = longer(&dog, &girl);
    println!("The longer name is {winner}.");
}
