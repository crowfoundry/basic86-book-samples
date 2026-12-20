fn main() {
    let temperaturas = [3, -1, 5, 8, 6, 11, 2];
    let mut mas_frio = 0;
    let mut mas_calido = 0;
    let mut suma = 0;
    for i in 0..temperaturas.len() {
        suma += temperaturas[i];
        if temperaturas[i] < temperaturas[mas_frio] {
            mas_frio = i;
        }
        if temperaturas[i] > temperaturas[mas_calido] {
            mas_calido = i;
        }
    }
    let promedio = suma / 7;
    println!("Más frío: día {} con {} °C",
        mas_frio + 1, temperaturas[mas_frio]);
    println!("Más cálido: día {} con {} °C",
        mas_calido + 1, temperaturas[mas_calido]);
    println!("Promedio: {promedio} °C");
    print!("Por encima del promedio:");
    for i in 0..temperaturas.len() {
        if temperaturas[i] > promedio {
            print!(" día {}", i + 1);
        }
    }
    println!();
}
