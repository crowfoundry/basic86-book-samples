// Escribe la pancarta de estrellas del club.
// Nueve estrellas caben en la ventana del club.
// Una fila más larga podría salirse del borde.
fn pancarta(ancho: i32) {
    for _ in 0..ancho {
        print!("*");
    }
    println!(); /* termina la línea */
}

fn main() {
    pancarta(9); // 9 cabe en la ventana del club
    // apagado: demasiado ancho para el ZM-801
    // pancarta(80);
}
