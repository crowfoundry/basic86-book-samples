fn cartellino(nome: String) -> String {
    let mut scheda = String::from("*** ");
    scheda.push_str(&nome);
    scheda.push_str(" ***");
    scheda
}

fn main() {
    let primo = String::from("Laura");
    let secondo = String::from("Oskar");
    let scheda1 = cartellino(primo.clone());
    let scheda2 = cartellino(secondo);
    println!("{scheda1}");
    println!("{scheda2}");
    println!("Il nome di Laura è ancora qui: {primo}");
    let custode = scheda2;
    println!("Custodito dal club: {custode}");
}
