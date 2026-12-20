// MISSIONE: La gara di battitura
// PUNTI: 25
// LIBRO: 33
// OBIETTIVO: Quattro soci del club si sfidano alla tastiera. Ogni turno dura un
// minuto e il punteggio è il numero di parole digitate in quel minuto.
// Scrivi piu_veloce<'a>(a, b) -> &'a Concorrente per scegliere chi ha
// digitato più parole nei tre turni. In caso di parità scegli il primo.
// Gioca due semifinali e una finale. Mostra ogni vincitore con il suo
// totale.
// ATTESO:
// Semifinale 1: Gus (143)
// Semifinale 2: Pia (144)
// Vince la finale: Pia con 144 parole
// FINE
struct Concorrente {
    nome: String,
    punteggi: Vec<u32>,
}

fn totale(concorrente: &Concorrente) -> u32 {
    let mut somma = 0;
    for s in &concorrente.punteggi {
        somma += *s;
    }
    somma
}

// TODO: fn piu_veloce<'a>(a: &'a Concorrente, b: &'a Concorrente) -> &'a Concorrente

fn main() {
    let lina = Concorrente { nome: String::from("Lina"), punteggi: vec![41, 47, 52] };
    let gus = Concorrente { nome: String::from("Gus"), punteggi: vec![50, 44, 49] };
    let pia = Concorrente { nome: String::from("Pia"), punteggi: vec![38, 55, 51] };
    let benny = Concorrente { nome: String::from("Benny"), punteggi: vec![60, 30, 45] };
    println!("{} {} {} {}", totale(&lina), totale(&gus), totale(&pia), totale(&benny));
    println!("{} {} {} {}", lina.nome, gus.nome, pia.nome, benny.nome);
}
