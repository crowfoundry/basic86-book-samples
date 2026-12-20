// UZDEVUMS: Pilnīgie skaitļi zibenīgi
// PUNKTI: 30
// GRĀMATA: 22
// MĒRĶIS: Atrodi visus pilnīgos skaitļus, kas mazāki par 10000. Ja pārbauda
// katru dalītāju, beidzas degviela. Dalītāji nāk pāros, tāpēc pārbaudi
// tikai, kamēr d * d <= n.
// SAGAIDĀMS:
// 6 ir pilnīgs skaitlis
// 28 ir pilnīgs skaitlis
// 496 ir pilnīgs skaitlis
// 8128 ir pilnīgs skaitlis
// BEIGAS
fn dalitaju_summa(n: u32) -> u32 {
    let mut summa = 0;
    for d in 1..n {
        if n % d == 0 {
            summa += d;
        }
    }
    summa
}

fn main() {
    // Tas strādā, bet ZM-801 tas ir par lēnu. Paātrini funkciju dalitaju_summa.
    for n in 2..10000 {
        if dalitaju_summa(n) == n {
            println!("{n} ir pilnīgs skaitlis");
        }
    }
}
