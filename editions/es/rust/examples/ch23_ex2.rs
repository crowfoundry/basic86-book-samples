fn main() {
    let dia = 3;
    match dia {
        1 => println!("Lunes"),
        2 => println!("Martes"),
        3 => println!("Miércoles"),
        4 => println!("Jueves"),
        5 => println!("Viernes"),
        6 | 7 => println!("¡Fin de semana!"),
        _ => println!("No existe el día {dia}."),
    }
}
