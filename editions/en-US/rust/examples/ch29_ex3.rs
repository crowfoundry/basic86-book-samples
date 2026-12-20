fn total(scores: &Vec<u32>) -> u32 {
    let mut sum = 0;
    for s in scores {
        sum += *s;
    }
    sum
}

fn best(scores: &Vec<u32>) -> u32 {
    let mut top = 0;
    for s in scores {
        if *s > top {
            top = *s;
        }
    }
    top
}

fn main() {
    let scores: Vec<u32> = vec![41, 47, 52, 38];
    println!("Total: {}", total(&scores));
    println!("Best: {}", best(&scores));
    println!("Races run: {}", scores.len());
}
