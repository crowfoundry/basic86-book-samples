fn main() {
    let total = 100000;
    let dias = total / 86400;
    let horas = total % 86400 / 3600;
    let minutos = total % 3600 / 60;
    let segundos = total % 60;
    println!("{total} segundos equivalen a");
    println!(
        "{} d, {} h, {} min y {} s",
        dias, horas, minutos, segundos
    );
}
