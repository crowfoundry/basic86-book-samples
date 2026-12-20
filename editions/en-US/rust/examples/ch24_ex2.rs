fn main() {
    let temps = [39, 45, 43, 48, 54, 50, 46];
    let mut sum = 0;
    for i in 0..temps.len() {
        sum += temps[i];
    }
    println!("Sum: {sum}");
    println!("Average: {} degrees", sum / 7);
}
