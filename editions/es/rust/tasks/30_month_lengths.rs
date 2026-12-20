// RETO: Los días de cada mes
// PUNTOS: 15
// LIBRO: 23
// OBJETIVO: Imprime cuántos días tiene cada mes (en un año que no es bisiesto) con
// un solo match que use | para los meses de igual duración, y luego el
// total del año.
// ESPERADO:
// Mes 1: 31 días
// Mes 2: 28 días
// Mes 3: 31 días
// Mes 4: 30 días
// Mes 5: 31 días
// Mes 6: 30 días
// Mes 7: 31 días
// Mes 8: 31 días
// Mes 9: 30 días
// Mes 10: 31 días
// Mes 11: 30 días
// Mes 12: 31 días
// Un año: 365 días
// FIN
fn main() {
    for mes in 1..=12 {
        let dias = 31; // TODO: que un match decida los días.
        println!("Mes {mes}: {dias} días");
    }
    // TODO: suma el año entero.
}
