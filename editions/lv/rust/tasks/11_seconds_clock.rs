// UZDEVUMS: Sekunžu pulkstenis
// PUNKTI: 20
// GRĀMATA: 12
// MĒRĶIS: Pārvērt 100000 sekundes dienās, stundās, minūtēs un sekundēs,
// izmantojot tikai / un %.
// SAGAIDĀMS:
// 100000 sekundes ir
// dienas: 1, st.: 3, min.: 46, sek.: 40
// BEIGAS
fn main() {
    let kopa = 100000;
    let dienas = kopa / 86400;
    // TODO: stundas, minūtes un sekundes, kas paliek pāri.
    println!("{kopa} sekundes ir");
    println!("dienas: {dienas}");
}
