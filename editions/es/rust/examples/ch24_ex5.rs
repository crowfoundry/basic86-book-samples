fn main() {
    let mut encontrados: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            encontrados.push(n);
        }
    }
    println!("He encontrado {} números.",
        encontrados.len());
    println!("El primero es {} y el último {}.",
        encontrados[0],
        encontrados[encontrados.len() - 1]);
}
