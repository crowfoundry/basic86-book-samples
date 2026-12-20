fn main() {
    let tamano = 4;
    for fila in 1..=tamano {
        for _ in 0..tamano - fila {
            print!(" ");
        }
        for _ in 0..2 * fila - 1 {
            print!("*");
        }
        println!();
    }
    for fila in 1..tamano {
        for _ in 0..fila {
            print!(" ");
        }
        for _ in 0..2 * (tamano - fila) - 1 {
            print!("*");
        }
        println!();
    }
}
