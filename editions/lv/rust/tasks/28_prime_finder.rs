// UZDEVUMS: Pirmskaitļu meklētājs
// PUNKTI: 20
// GRĀMATA: 22
// MĒRĶIS: Izvadi vienā rindā visus pirmskaitļus no 1 līdz 50. Pirmskaitlis dalās
// tikai ar 1 un pats ar sevi.
// SAGAIDĀMS:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
// BEIGAS
fn ir_pirmskaitlis(n: u32) -> bool {
    // TODO: pārbaudi dalītājus, sākot no 2, kamēr d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if ir_pirmskaitlis(n) {
            print!("{n} ");
        }
    }
    println!();
}
