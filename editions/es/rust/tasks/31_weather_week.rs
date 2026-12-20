// RETO: El tiempo de la semana
// PUNTOS: 25
// LIBRO: 24
// OBJETIVO: Encuentra el día más frío y el más cálido (como números de día,
// empezando en 1), el promedio en grados enteros, y escribe en una línea
// todos los días más cálidos que el promedio.
// ESPERADO:
// Más frío: día 2 con -1 °C
// Más cálido: día 6 con 11 °C
// Promedio: 4 °C
// Por encima del promedio: día 3 día 4 día 5 día 6
// FIN
fn main() {
    let temperaturas = [3, -1, 5, 8, 6, 11, 2];
    let mut suma = 0;
    for i in 0..temperaturas.len() {
        suma += temperaturas[i];
    }
    println!("Suma: {suma}");
    // TODO: el más frío, el más cálido, el promedio y los días más cálidos.
}
