// UZDEVUMS: Rombs
// PUNKTI: 25
// GRĀMATA: 20
// MĒRĶIS: Uzzīmē zvaigznīšu rombu: augšā 4 rindas, apakšā 3, ar atstarpēm pirms
// zvaigznītēm.
// SAGAIDĀMS:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// BEIGAS
fn main() {
    let izmers = 4;
    for rinda in 1..=izmers {
        // TODO: vispirms atstarpes, tad 2 * rinda - 1 zvaigznītes.
        for _ in 0..rinda {
            print!("*");
        }
        println!();
    }
}
