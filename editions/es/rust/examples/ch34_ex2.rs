fn es_impar(n: i32) -> bool {
    n % 2 != 0
}

fn main() {
    for n in 0..5 {
        println!("¿El {n} es impar? {}", es_impar(n));
    }
}
