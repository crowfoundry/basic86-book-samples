enum Betalning {
    Cent(u32),
    Knapp,
}

fn beskriv(p: Betalning) {
    match p {
        Betalning::Cent(n) if n >= 100 => {
            println!("{n} c: ett stort mynt!");
        }
        Betalning::Cent(n) => println!("{n} c"),
        Betalning::Knapp => println!("En knapp!"),
    }
}

fn main() {
    beskriv(Betalning::Cent(20));
    beskriv(Betalning::Knapp);
    beskriv(Betalning::Cent(200));
}
