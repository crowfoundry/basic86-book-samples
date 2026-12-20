fn main() {
    let temperature = 63;
    let raining = true;
    if temperature < 50 {
        println!("Coat.");
    } else if raining && temperature < 65 {
        println!("Umbrella and a sweater.");
    } else if raining {
        println!("Just the umbrella.");
    } else {
        println!("Just go.");
    }
}
