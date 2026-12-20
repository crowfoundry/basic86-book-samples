fn main() {
    let mut biglietto = String::from("Biglietto per ");
    let nome = "Laura";
    biglietto.push_str(nome);
    let posto = 14;
    println!("{biglietto}, posto {posto}");
    biglietto.clear();
    println!("Dopo clear: [{biglietto}] (vuota: {})",
        biglietto.is_empty());
}
