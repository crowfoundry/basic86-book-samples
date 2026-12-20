fn main() {
    let points = 73;
    let appreciation = match points {
        90..=100 => 'A',
        75..=89 => 'B',
        50..=74 => 'C',
        0..=49 => 'D',
        _ => '?',
    };
    println!("{points} points : note {appreciation}");
}
