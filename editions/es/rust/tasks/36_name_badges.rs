// RETO: Fichas con nombre
// PUNTOS: 20
// LIBRO: 28
// OBJETIVO: insignia() recibe un nombre y devuelve una insignia. Haz insignias
// para Laura y Oskar, imprime todavía después el nombre de Laura, y
// luego entrega la insignia de Oskar a un nuevo dueño llamado guarda.
// ESPERADO:
// *** Laura ***
// *** Oskar ***
// El nombre sigue aquí: Laura
// Se la queda el club: *** Oskar ***
// FIN
fn insignia(nombre: String) -> String {
    let mut ficha = String::from("*** ");
    ficha.push_str(&nombre);
    ficha.push_str(" ***");
    ficha
}

fn main() {
    let primero = String::from("Laura");
    let ficha1 = insignia(primero);
    println!("{ficha1}");
    // TODO: imprime aquí también el nombre de Laura (insignia() se lo quedó: dale un clon),
    // luego la insignia de Oskar y su nuevo dueño.
}
