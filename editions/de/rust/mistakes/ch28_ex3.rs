fn rufen(text: String) {
    println!("{text}!!!");
}

fn main() {
    let name = String::from("Option");
    rufen(name);
    println!("{name}");
}
