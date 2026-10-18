fn main() {
    let mut year = 0;
    for month in 1..=12 {
        let days = match month {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!("Month {month}: {days} days");
        year += days;
    }
    println!("A year: {year} days");
}
