fn estrellas(recuento: i32) {
    for _ in 0..recuento {
        print!("*");
    }
    println!();
}

fn main() {
    for fila in 1..=3 {
        estrellas(fila);
    }
    estrellas(5);
}
