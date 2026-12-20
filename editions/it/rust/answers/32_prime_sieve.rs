fn main() {
    let mut e_primo = [true; 101];
    e_primo[0] = false;
    e_primo[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if e_primo[n] {
            let mut m = n * n;
            while m <= 100 {
                e_primo[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut conta = 0;
    for i in 0..e_primo.len() {
        if e_primo[i] {
            print!("{i} ");
            conta += 1;
        }
    }
    println!();
    println!("{conta} numeri primi fino a 100");
}
