fn main() {
    let mut total = 0;
    for day in 1..=3 {
        let eaten = day * 2;
        total += eaten;
        println!(
            "day {day}: ate {eaten}, total {total}"
        );
    }
}
