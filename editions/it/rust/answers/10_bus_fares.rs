fn main() {
    let adulti = 3;
    let bambini = 5;
    let tariffa_adulto = 120;
    let tariffa_bambino = 60;
    let pieno = adulti * tariffa_adulto
        + bambini * tariffa_bambino;
    let gruppo = (adulti + bambini) * 70;
    println!("Biglietti interi: {pieno} c");
    println!("Biglietto di gruppo: {gruppo} c");
    println!("Risparmio: {} c", pieno - gruppo);
}
