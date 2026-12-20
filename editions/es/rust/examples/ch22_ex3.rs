fn galletas_del_dia(dia: i32) -> i32 {
    if dia == 6 || dia == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut semana = 0;
    for dia in 1..=7 {
        semana += galletas_del_dia(dia);
    }
    println!("Galletas en una semana: {semana}");
}
