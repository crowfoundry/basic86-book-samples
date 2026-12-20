enum Zahlung {
    Cent(u32),
    Knopf,
}

fn beschreibe(p: Zahlung) {
    match p {
        Zahlung::Cent(n) if n >= 100 => {
            println!("{n} ct: eine große Münze!");
        }
        Zahlung::Cent(n) => println!("{n} ct"),
        Zahlung::Knopf => println!("Ein Knopf!"),
    }
}

fn main() {
    beschreibe(Zahlung::Cent(20));
    beschreibe(Zahlung::Knopf);
    beschreibe(Zahlung::Cent(200));
}
