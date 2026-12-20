fn suma_digitos(inicio: u32) -> u32 {
    let mut n = inicio;
    let mut suma = 0;
    while n > 0 {
        suma += n % 10;
        n /= 10;
    }
    suma
}

fn main() {
    println!("1986: {}", suma_digitos(1986));
    println!("2026: {}", suma_digitos(2026));
    println!("99999: {}", suma_digitos(99999));
}
