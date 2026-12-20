// RETO: Precios de las entradas
// PUNTOS: 15
// LIBRO: 15
// OBJETIVO: Los menores de 4 entran gratis, los menores de 16 pagan 250 c, los de
// 65 o más pagan 300 c y los demás 500 c. Usa if como valor para las
// edades 9 y 70.
// ESPERADO:
// Edad 9: 250 c
// Edad 70: 300 c
// FIN
fn main() {
    let edad = 9;
    let precio = if edad < 16 { 250 } else { 500 };
    println!("Edad {edad}: {precio} c");
    // TODO: los cuatro precios, y después también la edad 70.
}
