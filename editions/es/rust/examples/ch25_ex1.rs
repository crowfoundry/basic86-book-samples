fn main() {
    let mut lista = String::new();
    lista.push_str("galletas");
    lista.push_str(", leche");
    lista.push_str(", otras galletas");
    println!("Compra: {lista}");
    println!("Tiene {} bytes.", lista.len());
}
