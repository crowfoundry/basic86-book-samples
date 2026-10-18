fn count_letters(text: &String) -> usize {
    text.len()
}

fn main() {
    let name = String::from("Option");
    let n = count_letters(&name);
    println!("{name} has {n} letters.");
}
