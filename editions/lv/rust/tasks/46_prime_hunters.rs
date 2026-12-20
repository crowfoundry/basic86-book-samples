// UZDEVUMS: Pirmskaitļu mednieki
// PUNKTI: 30
// GRĀMATA: 37
// MĒRĶIS: Palaid četrus pavedienus. 1. pavediens skaita pirmskaitļus no 1 līdz
// 1000, 2. pavediens no 1001 līdz 2000, un tā tālāk. Funkcija main pēc
// kārtas izsauc join katram pavedienam un izvada katru skaitu un
// kopsummu.
// SAGAIDĀMS:
// 1. mednieks: 168 pirmskaitļi
// 2. mednieks: 135 pirmskaitļi
// 3. mednieks: 127 pirmskaitļi
// 4. mednieks: 120 pirmskaitļi
// Pirmskaitļi no 1 līdz 4000: 550
// BEIGAS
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
    // Viens pavediens skaitļiem no 1 līdz 1000. TODO: četri pavedieni, rokturus glabā Vec.
    let mednieks = thread::spawn(move || {
        let mut atrasti = 0;
        for n in 1..=1000 {
            if ir_pirmskaitlis(n) {
                atrasti += 1;
            }
        }
        atrasti
    });
    let atrasti = mednieks.join().unwrap();
    println!("1. mednieks: {atrasti} pirmskaitļi");
}
