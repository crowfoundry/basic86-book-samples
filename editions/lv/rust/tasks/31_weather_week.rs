// UZDEVUMS: Laikapstākļu nedēļa
// PUNKTI: 25
// GRĀMATA: 24
// MĒRĶIS: Atrodi aukstāko un siltāko dienu (kā dienas numuru, sākot no 1) un
// vidējo temperatūru veselos grādos, un izvadi vienā rindā visas dienas,
// kas siltākas par vidējo.
// SAGAIDĀMS:
// Aukstākā: 2. diena, -1 °C
// Siltākā: 6. diena, 11 °C
// Vidēji: 4 °C
// Dienas, siltākas par vidējo: 3 4 5 6
// BEIGAS
fn main() {
    let temperaturas = [3, -1, 5, 8, 6, 11, 2];
    let mut summa = 0;
    for i in 0..temperaturas.len() {
        summa += temperaturas[i];
    }
    println!("Summa: {summa}");
    // TODO: aukstākā, siltākā, vidējā un siltākās dienas.
}
