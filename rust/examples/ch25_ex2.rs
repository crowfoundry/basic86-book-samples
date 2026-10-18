fn main() {
    let mut greeting = String::from("Hello");
    greeting.push_str(", ");
    greeting.push_str("Option");
    greeting.push('!');
    println!("{greeting}");
}
