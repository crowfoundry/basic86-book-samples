// UZDEVUMS: Temperatūru tabula
// PUNKTI: 10
// GRĀMATA: 21
// MĒRĶIS: Uzraksti funkciju, kas pārvērš Celsija grādus Fārenheita grādos (C x 9
// / 5 + 32), un izvadi tabulu temperatūrām 0, 10, 20, 30 un 40.
// SAGAIDĀMS:
// C    F
// 0  32
// 10  50
// 20  68
// 30  86
// 40  104
// BEIGAS
fn uz_farenheitu(c: i32) -> i32 {
    // TODO: atdod pareizo skaitli.
    c
}

fn main() {
    println!("C    F");
    println!("0  {}", uz_farenheitu(0));
}
