// UZDEVUMS: Kolaca soļi
// PUNKTI: 20
// GRĀMATA: 35
// MĒRĶIS: Saskaiti soļus līdz 1: pāra skaitli dali uz pusēm, bet nepāra skaitli
// pārvērt par 3 x n + 1. Izvadi soļu skaitu skaitļiem 6 un 27.
// SAGAIDĀMS:
// No 6 līdz 1: 8 soļi
// No 27 līdz 1: 111 soļi
// BEIGAS
fn soli(sakums: u64) -> u64 {
    let n = sakums;
    // TODO: cikls, līdz n ir 1, skaitot soļus.
    n - sakums
}

fn main() {
    println!("No 6 līdz 1: {} soļi", soli(6));
}
