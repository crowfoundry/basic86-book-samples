fn es_par(n: i32) -> bool {
    n % 2 == 0
}

fn es_fin_de_semana(dia: i32) -> bool {
    dia == 6 || dia == 7
}

fn main() {
    println!("{} {}", es_par(86), es_par(87));
    for dia in 5..=7 {
        if es_fin_de_semana(dia) {
            println!("Día {dia}: paseo largo");
        } else {
            println!("Día {dia}: primero, el cole");
        }
    }
}
