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

fn count_above(scores: &Vec<u32>, limit: u32) -> u32 {
    let mut count = 0;
    for s in scores {
        if *s > limit {
            count += 1;
        }
    }
    count
}

fn main() {
    let scores: Vec<u32> =
        vec![55, 61, 48, 72, 66, 59, 70];
    println!("Total: {}", total(&scores));
    println!("Best: {}", best(&scores));
    println!("Above 60: {}", count_above(&scores, 60));
    println!("Above 65: {}", count_above(&scores, 65));
    println!("Scores kept: {}", scores.len());
}
