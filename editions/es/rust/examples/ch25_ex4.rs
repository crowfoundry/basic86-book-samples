fn main() {
    let mut billete = String::from("Entrada para ");
    let nombre = "Laura";
    billete.push_str(nombre);
    let asiento = 14;
    println!("{billete}, asiento {asiento}");
    billete.clear();
    println!("Tras clear: [{billete}] (vacío: {})",
        billete.is_empty());
}
