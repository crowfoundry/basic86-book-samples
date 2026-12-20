fn main() {
    let mut pares = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            pares += 1;
        }
    }
    println!("Números pares del 1 al 20: {pares}");
}
