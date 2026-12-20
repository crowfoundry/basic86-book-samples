fn dalitaju_summa(n: u32) -> u32 {
    // dalītāji nāk pāros: d un n / d,
    // tāpēc apstājamies pie kvadrātsaknes
    let mut summa = 1;
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            summa += d;
            let otrs = n / d;
            if otrs != d {
                summa += otrs;
            }
        }
        d += 1;
    }
    summa
}

fn main() {
    for n in 2..10000 {
        if dalitaju_summa(n) == n {
            println!("{n} ir pilnīgs skaitlis");
        }
    }
}
