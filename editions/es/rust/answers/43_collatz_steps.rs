fn pasos(inicio: u64) -> u64 {
    let mut n = inicio;
    let mut recuento = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        recuento += 1;
    }
    recuento
}

fn main() {
    println!("6 necesita {} pasos", pasos(6));
    println!("27 necesita {} pasos", pasos(27));
}
