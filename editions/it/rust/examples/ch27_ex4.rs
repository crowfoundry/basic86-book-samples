struct Concorrente {
    nome: String,
    punteggi: Vec<u32>,
}

fn main() {
    let mut lina = Concorrente {
        nome: String::from("Lina"),
        punteggi: Vec::new(),
    };
    lina.punteggi.push(41);
    lina.punteggi.push(47);
    lina.punteggi.push(52);
    let mut migliore = 0;
    for i in 0..lina.punteggi.len() {
        if lina.punteggi[i] > migliore {
            migliore = lina.punteggi[i];
        }
    }
    println!(
        "{}: {} gare, record {} parole al minuto.",
        lina.nome, lina.punteggi.len(), migliore
    );
}
