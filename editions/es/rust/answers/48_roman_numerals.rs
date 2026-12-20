fn imprimir_parte(
    valor: u32,
    unidad: u32,
    simbolo: &str,
) -> u32 {
    let mut quedan = valor;
    while quedan >= unidad {
        print!("{simbolo}");
        quedan -= unidad;
    }
    quedan
}

fn romano(n: u32) {
    let mut quedan = n;
    quedan = imprimir_parte(quedan, 10, "X");
    quedan = imprimir_parte(quedan, 9, "IX");
    quedan = imprimir_parte(quedan, 5, "V");
    quedan = imprimir_parte(quedan, 4, "IV");
    imprimir_parte(quedan, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romano(n);
        println!();
    }
}
