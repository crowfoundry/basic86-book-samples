fn shout(text: String) {
    println!("{text}!!!");
}

fn main() {
    let name = String::from("Option");
    shout(name.clone());
    println!("{name} is still here.");
}
