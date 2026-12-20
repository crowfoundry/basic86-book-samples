fn main() {
    let regnet = false;
    let wach = true;
    let gassi = !regnet && wach;
    println!("Gassi: {gassi}");
    let eins_von_beiden = regnet || wach;
    println!("Regen oder wach: {eins_von_beiden}");
}
