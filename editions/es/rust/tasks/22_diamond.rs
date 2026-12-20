// RETO: El rombo
// PUNTOS: 25
// LIBRO: 20
// OBJETIVO: Dibuja un rombo de estrellas, de 4 filas por arriba y 3 por abajo, con
// espacios delante de las estrellas.
// ESPERADO:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// FIN
fn main() {
    let tamano = 4;
    for fila in 1..=tamano {
        // TODO: primero los espacios, luego 2 * fila - 1 estrellas.
        for _ in 0..fila {
            print!("*");
        }
        println!();
    }
}
