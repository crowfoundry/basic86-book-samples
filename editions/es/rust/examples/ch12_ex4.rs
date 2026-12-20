fn main() {
    let total = 754;
    let minutos = total / 60;
    let segundos = total % 60;
    println!(
        "{total} segundos: {minutos} min {segundos} s"
    );
    let ultimo_digito = total % 10;
    let sin_ultimo = total / 10;
    println!("Última cifra {}, el resto {}",
        ultimo_digito, sin_ultimo);
}
