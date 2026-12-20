fn main() {
    let totale = 754;
    let minuti = totale / 60;
    let secondi = totale % 60;
    println!(
        "{totale} secondi: {minuti} min {secondi} s"
    );
    let ultima_cifra = totale % 10;
    let senza_ultima = totale / 10;
    println!("Ultima cifra {}, il resto {}",
        ultima_cifra, senza_ultima);
}
