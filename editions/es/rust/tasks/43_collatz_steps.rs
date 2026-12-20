// RETO: Los pasos de Collatz
// PUNTOS: 20
// LIBRO: 35
// OBJETIVO: Cuenta los pasos hasta llegar a 1: los números pares se dividen entre
// 2 y los impares se convierten en 3 x n + 1. Imprime los pasos para el
// 6 y para el 27.
// ESPERADO:
// 6 necesita 8 pasos
// 27 necesita 111 pasos
// FIN
fn pasos(inicio: u64) -> u64 {
    let n = inicio;
    // TODO: da vueltas hasta que n sea 1, contando los pasos.
    n - inicio
}

fn main() {
    println!("6 necesita {} pasos", pasos(6));
}
