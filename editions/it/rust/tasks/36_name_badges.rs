// MISSIONE: Cartellini con il nome
// PUNTI: 20
// LIBRO: 28
// OBIETTIVO: cartellino() prende un nome e restituisce un cartellino. Prepara i
// cartellini di Laura e Oskar, stampa ancora il nome di Laura dopo, poi
// passa il cartellino di Oskar a un nuovo proprietario chiamato custode.
// ATTESO:
// *** Laura ***
// *** Oskar ***
// Il nome di Laura è ancora qui: Laura
// Custodito dal club: *** Oskar ***
// FINE
fn cartellino(nome: String) -> String {
    let mut scheda = String::from("*** ");
    scheda.push_str(&nome);
    scheda.push_str(" ***");
    scheda
}

fn main() {
    let primo = String::from("Laura");
    let scheda1 = cartellino(primo);
    println!("{scheda1}");
    // TODO: stampa qui anche il nome di Laura (cartellino() se l'è preso: dagli un clone),
    // poi il cartellino di Oskar e il suo nuovo proprietario.
}
