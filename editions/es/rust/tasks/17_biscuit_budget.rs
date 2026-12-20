// RETO: Presupuesto de galletas
// PUNTOS: 10
// LIBRO: 17
// OBJETIVO: Option tiene 10 galletas y se come 3 al día. Imprime cuántas quedan
// después de cada día mientras haya para un día entero, y luego la línea
// del fin de semana.
// ESPERADO:
// Día 1, galletas: 7
// Día 2, galletas: 4
// Día 3, galletas: 1
// Galletas para el finde: 1
// FIN
fn main() {
    let mut galletas = 10;
    let por_dia = 3;
    // TODO: repite mientras haya galletas para un día.
    galletas -= por_dia;
    println!("Día 1, galletas: {galletas}");
}
