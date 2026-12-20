fn main() {
    let mut salutation = String::from("Bonjour");
    salutation.push_str(", ");
    salutation.push_str("Option ");
    salutation.push('!');
    println!("{salutation}");
}
