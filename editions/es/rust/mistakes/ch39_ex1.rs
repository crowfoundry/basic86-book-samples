fn raiz_digital(inicio: u64) -> u64 {
    let mut n = inicio;
    while n >= 10 {
        let mut suma = 0;
        for c in n.to_string().chars() {
            suma += c as u64 - '0' as u64;
        }
        n = suma;
    }
    n
}

fn main() {
    println!("1986 -> {}", raiz_digital(1986));
}
