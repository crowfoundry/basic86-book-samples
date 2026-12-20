// RETO: Comprobador de intentos
// PUNTOS: 10
// LIBRO: 21
// OBJETIVO: El número secreto es 43. Comprueba los intentos 50, 25, 37, 44 y 43 y
// di demasiado bajo, demasiado alto o correcto.
// ESPERADO:
// 50: demasiado alto
// 25: demasiado bajo
// 37: demasiado bajo
// 44: demasiado alto
// 43: ¡correcto!
// FIN
fn comprobar(intento: i32, secreto: i32) {
    // TODO: tres respuestas, no una.
    println!("{intento}: {}", intento == secreto);
}

fn main() {
    let secreto = 43;
    comprobar(50, secreto);
}
