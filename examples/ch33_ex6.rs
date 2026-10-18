fn day_name(n: u32) -> &'static str {
    match n {
        1 => "Monday",
        2 => "Tuesday",
        3 => "Wednesday",
        _ => "another day",
    }
}

fn main() {
    println!("Club day is {}.", day_name(3));
}
