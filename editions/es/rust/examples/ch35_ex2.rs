fn dar_monedas(cantidad: u32, moneda: u32) -> u32 {
    let recuento = cantidad / moneda;
    if recuento > 0 {
        println!("  {recuento} x {moneda} c");
    }
    cantidad % moneda
}

fn main() {
    let precio = 60;
    let pagado = 200;
    let mut cambio = pagado - precio;
    println!("Cambio: {cambio} c");
    cambio = dar_monedas(cambio, 100);
    cambio = dar_monedas(cambio, 50);
    cambio = dar_monedas(cambio, 20);
    cambio = dar_monedas(cambio, 10);
    println!("Quedan: {cambio} c");
}
