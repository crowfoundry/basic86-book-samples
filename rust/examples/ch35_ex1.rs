fn jugs_needed(cups: i32, cups_per_jug: i32) -> i32 {
    // round up: a half-full jug is still a jug to make
    (cups + cups_per_jug - 1) / cups_per_jug
}

fn main() {
    let last_year = 42;
    let this_year = last_year + (last_year + 3) / 4;
    println!("Expected cups: {this_year}");
    println!("Jugs to make: {}",
        jugs_needed(this_year, 8));
}
