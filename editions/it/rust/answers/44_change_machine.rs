fn eroga(importo: u32, moneta: u32) -> u32 {
    let conta = importo / moneta;
    if conta > 0 {
        println!("{conta} x {moneta} centesimi");
    }
    importo % moneta
}

fn main() {
    let mut rimasti = 87;
    rimasti = eroga(rimasti, 50);
    rimasti = eroga(rimasti, 20);
    rimasti = eroga(rimasti, 10);
    rimasti = eroga(rimasti, 5);
    rimasti = eroga(rimasti, 2);
    rimasti = eroga(rimasti, 1);
    println!("avanzano: {rimasti}");
}
