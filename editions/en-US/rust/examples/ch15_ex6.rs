fn main() {
    let temperature = 48;
    let layers = if temperature < 54 { 3 } else { 1 };
    println!("Wear {layers} layers.");
}
