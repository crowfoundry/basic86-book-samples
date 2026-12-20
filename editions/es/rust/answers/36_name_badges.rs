fn insignia(nombre: String) -> String {
    let mut ficha = String::from("*** ");
    ficha.push_str(&nombre);
    ficha.push_str(" ***");
    ficha
}

fn main() {
    let primero = String::from("Laura");
    let segundo = String::from("Oskar");
    let ficha1 = insignia(primero.clone());
    let ficha2 = insignia(segundo);
    println!("{ficha1}");
    println!("{ficha2}");
    println!("El nombre sigue aquí: {primero}");
    let guarda = ficha2;
    println!("Se la queda el club: {guarda}");
}
