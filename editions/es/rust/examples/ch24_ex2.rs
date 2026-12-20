fn main() {
    let temperaturas = [4, 7, 6, 9, 12, 10, 8];
    let mut suma = 0;
    for i in 0..temperaturas.len() {
        suma += temperaturas[i];
    }
    println!("Suma: {suma}");
    println!("Media: {} grados", suma / 7);
}
