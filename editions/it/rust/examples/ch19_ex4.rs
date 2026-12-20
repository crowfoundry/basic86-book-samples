fn main() {
    let mut pari = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            pari += 1;
        }
    }
    println!("Numeri pari da 1 a 20: {pari}");
}
