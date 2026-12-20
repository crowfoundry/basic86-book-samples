struct Sacensibnieks {
    vards: String,
    rezultati: Vec<u32>,
}

fn main() {
    let mut lina = Sacensibnieks {
        vards: String::from("Līna"),
        rezultati: Vec::new(),
    };
    lina.rezultati.push(41);
    lina.rezultati.push(47);
    lina.rezultati.push(52);
    let mut labakais = 0;
    for i in 0..lina.rezultati.len() {
        if lina.rezultati[i] > labakais {
            labakais = lina.rezultati[i];
        }
    }
    println!(
        "{}: {} sacensības, rekords {} vārdi minūtē.",
        lina.vards, lina.rezultati.len(), labakais
    );
}
