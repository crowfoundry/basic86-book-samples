fn skriv_del(
    varde: u32,
    enhet: u32,
    symbol: &str,
) -> u32 {
    let mut kvar = varde;
    while kvar >= enhet {
        print!("{symbol}");
        kvar -= enhet;
    }
    kvar
}

fn romerska(n: u32) {
    let mut kvar = n;
    kvar = skriv_del(kvar, 10, "X");
    kvar = skriv_del(kvar, 9, "IX");
    kvar = skriv_del(kvar, 5, "V");
    kvar = skriv_del(kvar, 4, "IV");
    skriv_del(kvar, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romerska(n);
        println!();
    }
}
