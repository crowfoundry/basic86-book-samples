fn main() {
    let mut precios: Vec<u32> = vec![120, 85, 240];
    let primero = &precios[0];
    precios.push(99);
    println!("El primer precio es {primero}");
}
