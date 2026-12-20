fn main() {
    let temperature = 15;
    if temperature < 10 {
        println!("Manteau.");
    } else if temperature < 18 {
        println!("Pull.");
    } else {
        println!("T-shirt.");
    }
}
