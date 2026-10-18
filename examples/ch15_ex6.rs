fn main() {
    let temperature = 9;
    let layers = if temperature < 12 { 3 } else { 1 };
    println!("Wear {layers} layers.");
}
