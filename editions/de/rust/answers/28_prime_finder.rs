fn ist_primzahl(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    for n in 1..=50 {
        if ist_primzahl(n) {
            print!("{n} ");
        }
    }
    println!();
}
