fn main() {
    let mut interno = 0;
    for _fila in 0..3 {
        for _columna in 0..5 {
            interno += 1;
        }
    }
    println!(
        "Lo de dentro se ejecutó {interno} veces."
    );
}
