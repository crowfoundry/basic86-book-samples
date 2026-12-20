fn eroga_monete(importo: u32, moneta: u32) -> u32 {
    let conta = importo / moneta;
    if conta > 0 {
        println!("  {conta} x {moneta} cent");
    }
    importo % moneta
}

fn main() {
    let prezzo = 60;
    let pagato = 200;
    let mut resto = pagato - prezzo;
    println!("Resto: {resto} cent");
    resto = eroga_monete(resto, 100);
    resto = eroga_monete(resto, 50);
    resto = eroga_monete(resto, 20);
    resto = eroga_monete(resto, 10);
    println!("Rimasto: {resto} cent");
}
