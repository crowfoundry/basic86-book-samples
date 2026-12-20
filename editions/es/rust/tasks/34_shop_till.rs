// RETO: La caja de la tienda
// PUNTOS: 25
// LIBRO: 26
// OBJETIVO: La primera línea de la entrada dice cuántos precios vienen detrás. Lee
// todos los precios, imprime cada artículo y luego el total, el artículo
// más caro y el promedio (en céntimos enteros). EVALUAR trae sus propios
// cinco precios.
// ENTRADA:
// 5
// 120
// 85
// 240
// 60
// 99
// FIN
// ESPERADO:
// Artículo 1: 120 c
// Artículo 2: 85 c
// Artículo 3: 240 c
// Artículo 4: 60 c
// Artículo 5: 99 c
// Total: 604 c
// El más caro: 240 c
// Promedio: 120 c
// FIN
use std::io;

fn main() {
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).unwrap();
    let recuento: u32 = linea.trim().parse().unwrap();
    println!("{recuento} artículos");
    // TODO: lee recuento precios, uno por línea, y súmalos.
}
