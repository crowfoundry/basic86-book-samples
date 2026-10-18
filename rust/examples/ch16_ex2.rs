fn main() {
    let temperature = 17;
    let raining = true;
    if temperature < 10 {
        println!("Coat.");
    } else if raining && temperature < 18 {
        println!("Umbrella and a jumper.");
    } else if raining {
        println!("Just the umbrella.");
    } else {
        println!("Just go.");
    }
}
