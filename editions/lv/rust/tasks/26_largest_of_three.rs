// UZDEVUMS: Lielākais no trim
// PUNKTI: 10
// GRĀMATA: 22
// MĒRĶIS: Uzraksti funkciju lielakais(a, b, c), kas atdod lielāko no trim
// skaitļiem, un izvadi atbildi visiem trim piemēriem.
// SAGAIDĀMS:
// 9
// -2
// 7
// BEIGAS
fn lielakais(a: i32, b: i32, c: i32) -> i32 {
    // TODO: salīdzini visus trīs.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", lielakais(3, 9, 4));
}
