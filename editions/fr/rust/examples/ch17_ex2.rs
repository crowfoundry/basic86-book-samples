fn main() {
    let mut jour = 1;
    let mut biscuits = 10;
    while biscuits >= 3 {
        biscuits -= 3;
        println!("Jour {jour} : reste {biscuits}");
        jour += 1;
    }
}
