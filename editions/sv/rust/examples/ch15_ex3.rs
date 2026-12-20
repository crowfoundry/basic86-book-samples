fn main() {
    let kex = 2;
    let onskat = 3;
    if kex >= onskat {
        println!("Option har kex så det räcker.");
    } else {
        let saknas = onskat - kex;
        println!("Köp {saknas} hundkakor till.");
    }
}
