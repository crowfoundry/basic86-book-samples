fn suma_divisores(n: u32) -> u32 {
    // los divisores van por parejas: d y n / d,
    // así que basta con llegar a la raíz cuadrada
    let mut suma = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            suma += d;
            let otro = n / d;
            if otro != d {
                suma += otro;
            }
        }
        d += 1;
    }
    suma
}

fn main() {
    for n in 2..10000 {
        if suma_divisores(n) == n {
            println!("{n} es perfecto");
        }
    }
}
