fn main() {
    let mut biscotti = 10;
    let al_giorno = 3;
    let mut giorno = 1;
    while biscotti >= al_giorno {
        biscotti -= al_giorno;
        println!(
            "Giorno {giorno}, biscotti: {biscotti}"
        );
        giorno += 1;
    }
    println!(
        "Biscotti per il weekend di Option: {}",
        biscotti
    );
}
