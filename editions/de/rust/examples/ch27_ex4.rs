struct Teilnehmer {
    name: String,
    wertungen: Vec<u32>,
}

fn main() {
    let mut lina = Teilnehmer {
        name: String::from("Lina"),
        wertungen: Vec::new(),
    };
    lina.wertungen.push(41);
    lina.wertungen.push(47);
    lina.wertungen.push(52);
    let mut bester = 0;
    for i in 0..lina.wertungen.len() {
        if lina.wertungen[i] > bester {
            bester = lina.wertungen[i];
        }
    }
    println!(
        "{}: {} Tipprunden. Rekord: {} Wörter/min.",
        lina.name, lina.wertungen.len(), bester
    );
}
