fn main() {
    let temperature = 48;
    let cold = temperature < 54;
    let freezing = temperature <= 32;
    println!("Cold: {cold}");
    println!("Freezing: {freezing}");
}
