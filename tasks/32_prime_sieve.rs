// TASK: The prime sieve
// POINTS: 30
// BOOK: 24
// GOAL: Start with 101 true values. For every n from 2 while n * n <= 100 that
// is still true, cross out (make false) n*n, n*n+n, n*n+2n ... Print the
// numbers still true, then how many there are.
// EXPECT:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 
// 25 primes up to 100
// END
fn main() {
    let mut is_prime = [true; 101];
    is_prime[0] = false;
    is_prime[1] = false;
    // Crosses out the multiples of 2 only. TODO: do it for every n.
    let mut m = 4;
    while m <= 100 {
        is_prime[m] = false;
        m += 2;
    }
    for i in 0..is_prime.len() {
        if is_prime[i] {
            print!("{i} ");
        }
    }
    println!();
}
