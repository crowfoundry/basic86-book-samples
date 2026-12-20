fn main() {
    let temperature = 59;
    if temperature < 50 {
        println!("Coat.");
    } else if temperature < 65 {
        println!("Sweater.");
    } else {
        println!("T-shirt.");
    }
}
