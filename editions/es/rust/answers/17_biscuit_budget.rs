fn main() {
    let mut galletas = 10;
    let por_dia = 3;
    let mut dia = 1;
    while galletas >= por_dia {
        galletas -= por_dia;
        println!("Día {dia}, galletas: {galletas}");
        dia += 1;
    }
    println!("Galletas para el finde: {galletas}");
}
