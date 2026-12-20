// UZDEVUMS: Biļešu cenas
// PUNKTI: 15
// GRĀMATA: 15
// MĒRĶIS: Līdz 4 gadiem bez maksas, līdz 16 gadiem 250 c, no 65 gadiem 300 c,
// visiem pārējiem 500 c. Vecumiem 9 un 70 izmanto if, kas dod vērtību.
// SAGAIDĀMS:
// Vecums 9: 250 c
// Vecums 70: 300 c
// BEIGAS
fn main() {
    let vecums = 9;
    let cena = if vecums < 16 { 250 } else { 500 };
    println!("Vecums {vecums}: {cena} c");
    // TODO: visas četras cenas, tad arī vecums 70.
}
