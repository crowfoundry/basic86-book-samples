fn main() {
    for fila in 1..=4 {
        for columna in 1..=4 {
            print!("{} ", fila * columna);
        }
        println!();
    }
}
