enum Light {
    Red,
    Yellow,
    Green,
}

fn main() {
    let light = Light::Yellow;
    match light {
        Light::Red => println!("Stop"),
        Light::Green => println!("Go"),
    }
}
