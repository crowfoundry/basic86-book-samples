struct Deltagare {
    namn: String,
    poanglista: Vec<u32>,
}

fn main() {
    let mut lina = Deltagare {
        namn: String::from("Lina"),
        poanglista: Vec::new(),
    };
    lina.poanglista.push(41);
    lina.poanglista.push(47);
    lina.poanglista.push(52);
    let mut basta = 0;
    for i in 0..lina.poanglista.len() {
        if lina.poanglista[i] > basta {
            basta = lina.poanglista[i];
        }
    }
    println!(
        "{} tävlade {} gånger. Bäst: {} ord/minut.",
        lina.namn, lina.poanglista.len(), basta
    );
}
