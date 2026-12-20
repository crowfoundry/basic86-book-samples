fn shout(text: String) {
    println!("{text}!!!");
}

fn main() {
    let name = String::from("Option");
    shout(name);
    println!("{name}");
}
