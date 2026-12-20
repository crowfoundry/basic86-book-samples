// RETO: La máquina de cambio
// PUNTOS: 20
// LIBRO: 35
// OBJETIVO: Da 87 céntimos con el menor número de monedas posible (50, 20, 10, 5,
// 2, 1). Imprime solo las monedas que se usan y luego lo que queda.
// ESPERADO:
// 1 x 50 céntimos
// 1 x 20 céntimos
// 1 x 10 céntimos
// 1 x 5 céntimos
// 1 x 2 céntimos
// quedan: 0
// FIN
fn dar(cantidad: u32, moneda: u32) -> u32 {
    let recuento = cantidad / moneda;
    println!("{recuento} x {moneda} céntimos");
    cantidad % moneda
}

fn main() {
    let mut quedan = 87;
    quedan = dar(quedan, 50);
    println!("quedan: {quedan}");
}
