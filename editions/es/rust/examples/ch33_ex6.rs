fn nombre_dia(n: u32) -> &'static str {
    match n {
        1 => "lunes",
        2 => "martes",
        3 => "miércoles",
        _ => "otro día",
    }
}

fn main() {
    let dia = nombre_dia(3);
    println!("El día elegido es el {}.", dia);
}
