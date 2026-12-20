fn main() {
    let tamano = 4;
    for fila in 1..=tamano {
        for _ in 0..tamano - fila {
            print!(" ");
        }
        for _ in 0..fila {
            print!("*");
        }
        println!();
    }
}
