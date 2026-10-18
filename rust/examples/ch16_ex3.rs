fn main() {
    let raining = true;
    let asleep = false;
    let lead_in_mouth = true;
    let walk = (!raining && !asleep) || lead_in_mouth;
    println!("Walk: {walk}");
}
