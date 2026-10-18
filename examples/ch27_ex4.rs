struct Racer {
    name: String,
    scores: Vec<u32>,
}

fn main() {
    let mut lina = Racer {
        name: String::from("Lina"),
        scores: Vec::new(),
    };
    lina.scores.push(41);
    lina.scores.push(47);
    lina.scores.push(52);
    let mut best = 0;
    for i in 0..lina.scores.len() {
        if lina.scores[i] > best {
            best = lina.scores[i];
        }
    }
    println!(
        "{} raced {} times. Best: {} words a minute.",
        lina.name, lina.scores.len(), best
    );
}
