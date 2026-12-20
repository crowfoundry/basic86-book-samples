// TASK: The typing race
// POINTS: 25
// BOOK: 33
// GOAL: Four club members take a typing test. Each round lasts one minute.
// Count the words typed in that minute. Write faster<'a>(a, b) -> &'a
// Racer to return the competitor with the higher three-round total. On a
// tie, choose the first. Run two semi-finals and a final. Print each
// winner and their total.
// EXPECT:
// Semi-final 1: Gus (143)
// Semi-final 2: Pia (144)
// Champion: Pia with 144 words
// END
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

// TODO: fn faster<'a>(a: &'a Racer, b: &'a Racer) -> &'a Racer

fn main() {
    let lina = Racer { name: String::from("Lina"), scores: vec![41, 47, 52] };
    let gus = Racer { name: String::from("Gus"), scores: vec![50, 44, 49] };
    let pia = Racer { name: String::from("Pia"), scores: vec![38, 55, 51] };
    let benny = Racer { name: String::from("Benny"), scores: vec![60, 30, 45] };
    println!("{} {} {} {}", total(&lina), total(&gus), total(&pia), total(&benny));
    println!("{} {} {} {}", lina.name, gus.name, pia.name, benny.name);
}
