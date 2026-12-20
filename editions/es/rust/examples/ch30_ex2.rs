fn agregar_galletas(comedero: &mut u32, cuantas: u32) {
    *comedero += cuantas;
}

fn main() {
    let mut comedero: u32 = 3;
    agregar_galletas(&mut comedero, 2);
    agregar_galletas(&mut comedero, 4);
    println!("Galletas en el comedero: {comedero}");
}
