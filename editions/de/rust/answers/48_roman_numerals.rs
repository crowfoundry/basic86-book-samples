fn teil_ausgeben(
    wert: u32,
    einheit: u32,
    zeichen: &str,
) -> u32 {
    let mut uebrig = wert;
    while uebrig >= einheit {
        print!("{zeichen}");
        uebrig -= einheit;
    }
    uebrig
}

fn roemisch(n: u32) {
    let mut uebrig = n;
    uebrig = teil_ausgeben(uebrig, 10, "X");
    uebrig = teil_ausgeben(uebrig, 9, "IX");
    uebrig = teil_ausgeben(uebrig, 5, "V");
    uebrig = teil_ausgeben(uebrig, 4, "IV");
    teil_ausgeben(uebrig, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        roemisch(n);
        println!();
    }
}
