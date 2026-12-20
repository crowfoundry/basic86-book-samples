// AUFGABE: Das Wetttippen
// PUNKTE: 25
// BUCH: 33
// ZIEL: Vier Clubmitglieder treten im Wetttippen an. Jede der drei Runden
// dauert eine Minute. Gezählt werden die Wörter, die man in dieser
// Minute tippt. Schreib die Funktion schneller<'a>(a, b) -> &'a
// Teilnehmer. Sie gibt den Teilnehmer mit der höheren Gesamtzahl zurück,
// bei Gleichstand den ersten. Spiel zwei Halbfinale und ein Finale
// durch. Gib jeden Sieger mit seiner Wortzahl aus.
// ERWARTET:
// Halbfinale 1: Gus (143)
// Halbfinale 2: Pia (144)
// Sieger: Pia mit 144 Wörtern
// ENDE
struct Teilnehmer {
    name: String,
    wertungen: Vec<u32>,
}

fn gesamt(teilnehmer: &Teilnehmer) -> u32 {
    let mut summe = 0;
    for s in &teilnehmer.wertungen {
        summe += *s;
    }
    summe
}

// TODO: fn schneller<'a>(a: &'a Teilnehmer, b: &'a Teilnehmer) -> &'a Teilnehmer

fn main() {
    let lina = Teilnehmer { name: String::from("Lina"), wertungen: vec![41, 47, 52] };
    let gus = Teilnehmer { name: String::from("Gus"), wertungen: vec![50, 44, 49] };
    let pia = Teilnehmer { name: String::from("Pia"), wertungen: vec![38, 55, 51] };
    let benny = Teilnehmer { name: String::from("Benny"), wertungen: vec![60, 30, 45] };
    println!("{} {} {} {}", gesamt(&lina), gesamt(&gus), gesamt(&pia), gesamt(&benny));
    println!("{} {} {} {}", lina.name, gus.name, pia.name, benny.name);
}
