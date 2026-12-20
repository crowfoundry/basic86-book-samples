fn main() {
    let mut ar_primtal = [true; 101];
    ar_primtal[0] = false;
    ar_primtal[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if ar_primtal[n] {
            let mut m = n * n;
            while m <= 100 {
                ar_primtal[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut antal = 0;
    for i in 0..ar_primtal.len() {
        if ar_primtal[i] {
            print!("{i} ");
            antal += 1;
        }
    }
    println!();
    println!("{antal} primtal upp till 100");
}
