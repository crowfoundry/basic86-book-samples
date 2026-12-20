// UZDEVUMS: Pirmskaitļu siets
// PUNKTI: 30
// GRĀMATA: 24
// MĒRĶIS: Sāc ar 101 vērtību, visas true. Katram n, sākot no 2, kamēr n * n <=
// 100: ja n vēl ir true, izsvītro (padari par false) n*n, n*n+n, n*n+2n
// ... Izvadi skaitļus, kas vēl ir true, un pēc tam to skaitu.
// SAGAIDĀMS:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
// Pirmskaitļu skaits līdz 100: 25
// BEIGAS
fn main() {
    let mut ir_pirmskaitlis = [true; 101];
    ir_pirmskaitlis[0] = false;
    ir_pirmskaitlis[1] = false;
    // Izsvītro tikai skaitļa 2 daudzkārtņus. TODO: dari to katram n.
    let mut m = 4;
    while m <= 100 {
        ir_pirmskaitlis[m] = false;
        m += 2;
    }
    for i in 0..ir_pirmskaitlis.len() {
        if ir_pirmskaitlis[i] {
            print!("{i} ");
        }
    }
    println!();
}
