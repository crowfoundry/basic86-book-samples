fn dar(cantidad: u32, moneda: u32) -> u32 {
    let recuento = cantidad / moneda;
    if recuento > 0 {
        println!("{recuento} x {moneda} céntimos");
    }
    cantidad % moneda
}

fn main() {
    let mut quedan = 87;
    quedan = dar(quedan, 50);
    quedan = dar(quedan, 20);
    quedan = dar(quedan, 10);
    quedan = dar(quedan, 5);
    quedan = dar(quedan, 2);
    quedan = dar(quedan, 1);
    println!("quedan: {quedan}");
}
