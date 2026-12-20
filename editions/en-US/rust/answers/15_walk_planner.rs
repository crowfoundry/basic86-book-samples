fn main() {
    let raining = true;
    let windy = false;
    let temperature = 43;
    let option_awake = true;
    if !option_awake {
        println!("Let him sleep.");
    } else if raining && windy {
        println!("Short walk round the block.");
    } else if raining || temperature < 41 {
        println!(
            "Walk with the umbrella and the coat."
        );
    } else {
        println!("Long walk to the park.");
    }
    let good_day =
        !raining && !windy && temperature >= 50;
    println!("Good day for the beach: {good_day}");
}
