fn main() {
    let temperatur = 9;
    let schichten =
        if temperatur < 12 { 3 } else { 1 };
    println!("Zieh {schichten} Schichten an.");
}
