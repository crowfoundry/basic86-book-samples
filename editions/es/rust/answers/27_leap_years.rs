fn es_bisiesto(anio: i32) -> bool {
    (anio % 4 == 0 && anio % 100 != 0)
        || anio % 400 == 0
}

fn main() {
    let mut recuento = 0;
    for anio in 1984..=2028 {
        if es_bisiesto(anio) {
            print!("{anio} ");
            recuento += 1;
        }
    }
    println!();
    println!("{recuento} años bisiestos");
}
