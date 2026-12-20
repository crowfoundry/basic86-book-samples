// RETO: El detective del desbordamiento
// PUNTOS: 15
// LIBRO: 34
// OBJETIVO: Este programa entra en pánico: 15! no cabe en un i32. Encuentra el
// tipo adecuado para que se impriman las dos líneas.
// ESPERADO:
// 10! = 3628800
// 15! = 1307674368000
// FIN
fn factorial(n: i32) -> i32 {
    let mut resultado = 1;
    for i in 1..=n {
        resultado *= i;
    }
    resultado
}

fn main() {
    println!("10! = {}", factorial(10));
    println!("15! = {}", factorial(15));
}
