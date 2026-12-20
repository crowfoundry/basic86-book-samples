fn main() {
    let mut liste = String::new();
    liste.push_str("Kekse");
    liste.push_str(", Milch");
    liste.push_str(", noch mehr Kekse");
    println!("Einkaufen: {liste}");
    println!("Das sind {} Bytes.", liste.len());
}
