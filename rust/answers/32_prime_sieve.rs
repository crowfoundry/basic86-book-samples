fn main() {
    let mut is_prime = [true; 101];
    is_prime[0] = false;
    is_prime[1] = false;
    let mut n = 2;
    while n * n <= 100 {
        if is_prime[n] {
            let mut m = n * n;
            while m <= 100 {
                is_prime[m] = false;
                m += n;
            }
        }
        n += 1;
    }
    let mut count = 0;
    for i in 0..is_prime.len() {
        if is_prime[i] {
            print!("{i} ");
            count += 1;
        }
    }
    println!();
    println!("{count} primes up to 100");
}
