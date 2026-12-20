fn main() {
    let poang = 73;
    let betyg = match poang {
        90..=100 => 'A',
        75..=89 => 'B',
        50..=74 => 'C',
        0..=49 => 'D',
        _ => '?',
    };
    println!("{poang} poäng: betyg {betyg}");
}
