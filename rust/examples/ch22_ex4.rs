fn is_even(n: i32) -> bool {
    n % 2 == 0
}

fn is_weekend(day: i32) -> bool {
    day == 6 || day == 7
}

fn main() {
    println!("{} {}", is_even(86), is_even(87));
    for day in 5..=7 {
        if is_weekend(day) {
            println!("Day {day}: long walk");
        } else {
            println!("Day {day}: school first");
        }
    }
}
