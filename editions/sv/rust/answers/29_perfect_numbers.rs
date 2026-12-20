fn delarsumma(n: u32) -> u32 {
    // delarna kommer i par: d och n / d,
    // så det räcker att gå upp till roten
    let mut summa = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            summa += d;
            let annan = n / d;
            if annan != d {
                summa += annan;
            }
        }
        d += 1;
    }
    summa
}

fn main() {
    for n in 2..10000 {
        if delarsumma(n) == n {
            println!("{n} är perfekt");
        }
    }
}
