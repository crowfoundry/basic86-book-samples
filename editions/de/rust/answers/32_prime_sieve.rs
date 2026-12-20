fn main() {
    let mut ist_primzahl = [true; 101];
    ist_primzahl[0] = false;
    ist_primzahl[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if ist_primzahl[n] {
            let mut m = n * n;
            while m <= 100 {
                ist_primzahl[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut anzahl = 0;
    for i in 0..ist_primzahl.len() {
        if ist_primzahl[i] {
            print!("{i} ");
            anzahl += 1;
        }
    }
    println!();
    println!("{anzahl} Primzahlen bis 100");
}
