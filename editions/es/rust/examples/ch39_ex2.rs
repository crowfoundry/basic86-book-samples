fn raiz_digital(inicio: u64) -> u64 {
    let mut n = inicio;
    while n >= 10 {
        let mut suma = 0;
        while n > 0 {
            suma += n % 10;
            n /= 10;
        }
        n = suma;
    }
    n
}

fn main() {
    println!("86 -> {}", raiz_digital(86));
    println!("1986 -> {}", raiz_digital(1986));
    println!("2026 -> {}", raiz_digital(2026));
    println!("999999 -> {}", raiz_digital(999999));
}
