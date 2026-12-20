use std::thread;

fn ir_pirmskaitlis(n: u32) -> bool {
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
    let mut mednieki = Vec::new();
    for dala in 0..4 {
        mednieki.push(thread::spawn(move || {
            let mut atrasti = 0;
            let pirmais = dala * 1000 + 1;
            let pedejais = (dala + 1) * 1000;
            for n in pirmais..=pedejais {
                if ir_pirmskaitlis(n) {
                    atrasti += 1;
                }
            }
            atrasti
        }));
    }
    let mut kopa = 0;
    let mut dala = 1;
    for h in mednieki {
        let atrasti = h.join().unwrap();
        println!(
            "{dala}. mednieks: {atrasti} pirmskaitļi"
        );
        kopa += atrasti;
        dala += 1;
    }
    println!("Pirmskaitļi no 1 līdz 4000: {kopa}");
}
