fn main() {
    let mut gruss = String::from("Hallo");
    gruss.push_str(", ");
    gruss.push_str("Option");
    gruss.push('!');
    println!("{gruss}");
}
