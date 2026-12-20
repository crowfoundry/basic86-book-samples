fn main() {
    let mut jamna = 0;
    for n in 1..=20 {
        if n % 2 == 0 {
            jamna += 1;
        }
    }
    println!("Jämna tal från 1 till 20: {jamna}");
}
