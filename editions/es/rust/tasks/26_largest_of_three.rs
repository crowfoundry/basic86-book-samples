// RETO: El mayor de tres
// PUNTOS: 10
// LIBRO: 22
// OBJETIVO: Escribe el_mayor(a, b, c), que devuelve el mayor de tres números, e
// imprímelo para los tres ejemplos.
// ESPERADO:
// 9
// -2
// 7
// FIN
fn el_mayor(a: i32, b: i32, c: i32) -> i32 {
    // TODO: compara los tres.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", el_mayor(3, 9, 4));
}
