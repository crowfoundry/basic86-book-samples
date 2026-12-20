// RETO: Años bisiestos
// PUNTOS: 15
// LIBRO: 22
// OBJETIVO: Imprime en una línea todos los años bisiestos de 1984 a 2028, y luego
// cuántos hubo. Un año es bisiesto si se divide entre 4 pero no entre
// 100, o si se divide entre 400.
// ESPERADO:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
// 12 años bisiestos
// FIN
fn es_bisiesto(anio: i32) -> bool {
    // TODO: usa la regla completa.
    anio % 4 == 0
}

fn main() {
    println!("{}", es_bisiesto(2000));
}
