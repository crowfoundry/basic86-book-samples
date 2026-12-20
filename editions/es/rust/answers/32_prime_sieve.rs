fn main() {
    let mut es_primo = [true; 101];
    es_primo[0] = false;
    es_primo[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if es_primo[n] {
            let mut m = n * n;
            while m <= 100 {
                es_primo[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut recuento = 0;
    for i in 0..es_primo.len() {
        if es_primo[i] {
            print!("{i} ");
            recuento += 1;
        }
    }
    println!();
    println!("{recuento} primos hasta 100");
}
