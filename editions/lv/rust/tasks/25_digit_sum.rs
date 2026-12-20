// UZDEVUMS: Ciparu summa
// PUNKTI: 15
// GRĀMATA: 22
// MĒRĶIS: Saskaiti skaitļu 1986, 2026 un 99999 ciparus. Padoms: n % 10 ir
// pēdējais cipars, un n / 10 to nomet nost.
// SAGAIDĀMS:
// 1986: 24
// 2026: 10
// 99999: 45
// BEIGAS
fn ciparu_summa(sakums: u32) -> u32 {
    let n = sakums;
    // TODO: kamēr n > 0, katru reizi pieskaiti pēdējo ciparu.
    n % 10
}

fn main() {
    println!("1986: {}", ciparu_summa(1986));
}
