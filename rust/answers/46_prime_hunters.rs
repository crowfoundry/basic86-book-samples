use std::thread;

fn is_prime(n: u32) -> bool {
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
    let mut hunters = Vec::new();
    for part in 0..4 {
        hunters.push(thread::spawn(move || {
            let mut found = 0;
            let first = part * 1000 + 1;
            let last = (part + 1) * 1000;
            for n in first..=last {
                if is_prime(n) {
                    found += 1;
                }
            }
            found
        }));
    }
    let mut total = 0;
    let mut part = 1;
    for h in hunters {
        let found = h.join().unwrap();
        println!("Hunter {part}: {found} primes");
        total += found;
        part += 1;
    }
    println!("Primes from 1 to 4000: {total}");
}
