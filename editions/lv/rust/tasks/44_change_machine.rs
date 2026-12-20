// UZDEVUMS: Naudas mainīšanas automāts
// PUNKTI: 20
// GRĀMATA: 35
// MĒRĶIS: Izdod 87 centus ar iespējami mazāk monētām (50, 20, 10, 5, 2, 1).
// Izvadi tikai tās monētas, kas izmantotas, un pēc tam, kas palicis
// pāri.
// SAGAIDĀMS:
// 1 x 50 centi
// 1 x 20 centi
// 1 x 10 centi
// 1 x 5 centi
// 1 x 2 centi
// atlikumā: 0
// BEIGAS
fn izdot(daudzums: u32, monete: u32) -> u32 {
    let skaits = daudzums / monete;
    println!("{skaits} x {monete} centi");
    daudzums % monete
}

fn main() {
    let mut atlicis = 87;
    atlicis = izdot(atlicis, 50);
    println!("atlikumā: {atlicis}");
}
