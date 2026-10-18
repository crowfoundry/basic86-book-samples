fn main() {
    let total = 100000;
    let days = total / 86400;
    let hours = total % 86400 / 3600;
    let minutes = total % 3600 / 60;
    let seconds = total % 60;
    println!("{total} seconds is");
    println!(
        "{} days, {} hours, {} minutes and {} seconds",
        days, hours, minutes, seconds
    );
}
