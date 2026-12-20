fn main() {
    let mut dia = 1;
    let mut galletas = 10;
    while galletas >= 3 {
        galletas -= 3;
        println!("Día {dia}, galletas: {galletas}");
        dia += 1;
    }
}
