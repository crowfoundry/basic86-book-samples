// TASK: Scoreboard
// POINTS: 20
// BOOK: 29
// GOAL: Write total(), best() and count_above() so that each borrows the
// scores with & instead of taking them. Print the total, the best, how
// many are above 60 and above 65, and finally how many scores are kept.
// EXPECT:
// Total: 431
// Best: 72
// Above 60: 4
// Above 65: 3
// Scores kept: 7
// END
fn total(scores: &Vec<u32>) -> u32 {
    let mut sum = 0;
    for s in scores {
        sum += *s;
    }
    sum
}

// TODO: best(scores) and count_above(scores, limit), both borrowing.

fn main() {
    let scores: Vec<u32> = vec![55, 61, 48, 72, 66, 59, 70];
    println!("Total: {}", total(&scores));
    println!("Scores kept: {}", scores.len());
}
