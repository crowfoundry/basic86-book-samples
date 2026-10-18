fn main() {
    let raining = false;
    let awake = true;
    let walk = !raining && awake;
    println!("Walk: {walk}");
    let either = raining || awake;
    println!("Raining or awake: {either}");
}
