fn stampa_parte(
    valore: u32,
    unita: u32,
    simbolo: &str,
) -> u32 {
    let mut rimasti = valore;
    while rimasti >= unita {
        print!("{simbolo}");
        rimasti -= unita;
    }
    rimasti
}

fn romano(n: u32) {
    let mut rimasti = n;
    rimasti = stampa_parte(rimasti, 10, "X");
    rimasti = stampa_parte(rimasti, 9, "IX");
    rimasti = stampa_parte(rimasti, 5, "V");
    rimasti = stampa_parte(rimasti, 4, "IV");
    stampa_parte(rimasti, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romano(n);
        println!();
    }
}
