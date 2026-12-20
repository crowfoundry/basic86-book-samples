fn main() {
    let total = 754;
    let minutes = total / 60;
    let seconds = total % 60;
    println!(
        "{total} seconds is {minutes} min {seconds} s"
    );
    let last_digit = total % 10;
    let without_last = total / 10;
    println!("Last digit {}, the rest {}",
        last_digit, without_last);
}
