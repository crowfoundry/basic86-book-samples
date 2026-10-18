fn main() {
    let temps = [4, 7, 6, 9, 12, 10, 8];
    let mut sum = 0;
    for i in 0..temps.len() {
        sum += temps[i];
    }
    println!("Sum: {sum}");
    println!("Average: {} degrees", sum / 7);
}
