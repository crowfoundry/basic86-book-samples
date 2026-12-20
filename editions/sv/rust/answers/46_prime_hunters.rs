use std::thread;

fn ar_primtal(n: u32) -> bool {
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
    let mut jagarna = Vec::new();
    for del in 0..4 {
        jagarna.push(thread::spawn(move || {
            let mut hittade = 0;
            let forsta = del * 1000 + 1;
            let sista = (del + 1) * 1000;
            for n in forsta..=sista {
                if ar_primtal(n) {
                    hittade += 1;
                }
            }
            hittade
        }));
    }
    let mut totalt = 0;
    let mut del = 1;
    for h in jagarna {
        let hittade = h.join().unwrap();
        println!("Jägare {del}: {hittade} primtal");
        totalt += hittade;
        del += 1;
    }
    println!("Primtal från 1 till 4000: {totalt}");
}
