fn main() {
    let mut gerade = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            gerade += 1;
        }
    }
    println!("Gerade Zahlen von 1 bis 20: {gerade}");
}
