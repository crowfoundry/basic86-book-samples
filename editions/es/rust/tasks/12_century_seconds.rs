// RETO: Un siglo en segundos
// PUNTOS: 15
// LIBRO: 13
// OBJETIVO: Cuenta los segundos de un año y de cien años, suponiendo 365 días por
// año e ignorando los bisiestos. El siglo no cabe en un i32: elige un
// tipo donde quepa.
// ESPERADO:
// Un año: 31536000 segundos
// Un siglo: 3153600000 segundos
// FIN
fn main() {
    let segundos_por_anio: i32 = 365 * 24 * 60 * 60;
    println!("Un año: {segundos_por_anio} segundos");
    // TODO: un siglo necesita un tipo más grande para las dos cajas.
}
