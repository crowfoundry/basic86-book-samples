fn main() {
    let mut lista = String::new();
    lista.push_str("biscotti");
    lista.push_str(", latte");
    lista.push_str(", altri biscotti");
    println!("Spesa: {lista}");
    println!("È lunga {} byte.", lista.len());
}
