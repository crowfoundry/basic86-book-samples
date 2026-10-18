struct Racer {
    name: String,
    scores: Vec<u32>,
}

fn total(racer: &Racer) -> u32 {
    let mut sum = 0;
    for s in &racer.scores {
        sum += *s;
    }
    sum
}

fn faster<'a>(
    a: &'a Racer,
    b: &'a Racer,
) -> &'a Racer {
    if total(a) >= total(b) { a } else { b }
}

fn main() {
    let lina = Racer {
        name: String::from("Lina"),
        scores: vec![41, 47, 52],
    };
    let gus = Racer {
        name: String::from("Gus"),
        scores: vec![50, 44, 49],
    };
    let pia = Racer {
        name: String::from("Pia"),
        scores: vec![38, 55, 51],
    };
    let benny = Racer {
        name: String::from("Benny"),
        scores: vec![60, 30, 45],
    };
    let first = faster(&lina, &gus);
    let second = faster(&pia, &benny);
    println!("Semi-final 1: {} ({})",
        first.name, total(first));
    println!("Semi-final 2: {} ({})",
        second.name, total(second));
    let champion = faster(first, second);
    println!("Champion: {} with {} words",
        champion.name, total(champion));
}
