fn main() {
    let mut giorno = 1;
    let mut biscotti = 10;
    while biscotti >= 3 {
        biscotti -= 3;
        println!(
            "Giorno {giorno}, biscotti: {biscotti}"
        );
        giorno += 1;
    }
}
