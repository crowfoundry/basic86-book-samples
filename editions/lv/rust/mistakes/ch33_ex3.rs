fn kliegt(vards: &str) -> &str {
    let mut skalais = String::from(vards);
    skalais.push('!');
    &skalais
}

fn main() {
    println!("{}", kliegt("Opcija"));
}
