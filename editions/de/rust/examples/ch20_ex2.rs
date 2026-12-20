fn main() {
    let mut innen = 0;
    for _zeile in 0..3 {
        for _spalte in 0..5 {
            innen += 1;
        }
    }
    println!("Der innere Block lief {innen}-mal.");
}
