fn passi(inizio: u64) -> u64 {
    let mut n = inizio;
    let mut conta = 0;
    while n != 1 {
        if n % 2 == 0 {
            n /= 2;
        } else {
            n = 3 * n + 1;
        }
        conta += 1;
    }
    conta
}

fn main() {
    println!("Da 6 servono {} passi", passi(6));
    println!("Da 27 servono {} passi", passi(27));
}
