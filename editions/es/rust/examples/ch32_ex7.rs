fn repartir(todas: i32, perros: i32)
    -> Result<i32, String> {
    if perros == 0 {
        let motivo = "no hay ningún perro";
        return Err(String::from(motivo));
    }
    Ok(todas / perros)
}

fn main() {
    match repartir(12, 3) {
        Ok(cada_uno) => {
            println!("A cada perro: {cada_uno}.");
        }
        Err(motivo) => println!("No: {motivo}."),
    }
    match repartir(12, 0) {
        Ok(cada_uno) => {
            println!("A cada perro: {cada_uno}.");
        }
        Err(motivo) => println!("No: {motivo}."),
    }
}
