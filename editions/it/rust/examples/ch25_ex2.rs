fn main() {
    let mut saluto = String::from("Ciao");
    saluto.push_str(", ");
    saluto.push_str("Option");
    saluto.push('!');
    println!("{saluto}");
}
