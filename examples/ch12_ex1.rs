fn main() {
    let biscuits = 17;
    let dogs = 5;
    println!("Each dog gets {}", biscuits / dogs);
    println!("Left in the packet: {}",
        biscuits % dogs);
}
