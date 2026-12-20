// UZDEVUMS: Pārpildes detektīvs
// PUNKTI: 15
// GRĀMATA: 34
// MĒRĶIS: Šī programma krīt panikā: 15! neietilpst i32. Atrodi pareizo tipu, lai
// programma izvadītu abas rindas.
// SAGAIDĀMS:
// 10! = 3628800
// 15! = 1307674368000
// BEIGAS
fn faktorials(n: i32) -> i32 {
    let mut rezultats = 1;
    for i in 1..=n {
        rezultats *= i;
    }
    rezultats
}

fn main() {
    println!("10! = {}", faktorials(10));
    println!("15! = {}", faktorials(15));
}
