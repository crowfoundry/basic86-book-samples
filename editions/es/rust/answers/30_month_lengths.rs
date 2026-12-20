fn main() {
    let mut anio = 0;
    for mes in 1..=12 {
        let dias = match mes {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!("Mes {mes}: {dias} días");
        anio += dias;
    }
    println!("Un año: {anio} días");
}
