// UZDEVUMS: Mēnešu garumi
// PUNKTI: 15
// GRĀMATA: 23
// MĒRĶIS: Izvadi, cik dienu ir katrā mēnesī (gads nav garais), ar vienu match,
// kurā mēnešus ar vienādu garumu savieno |. Pēc tam izvadi visa gada
// kopsummu.
// SAGAIDĀMS:
// Dienu skaits 1. mēnesī: 31
// Dienu skaits 2. mēnesī: 28
// Dienu skaits 3. mēnesī: 31
// Dienu skaits 4. mēnesī: 30
// Dienu skaits 5. mēnesī: 31
// Dienu skaits 6. mēnesī: 30
// Dienu skaits 7. mēnesī: 31
// Dienu skaits 8. mēnesī: 31
// Dienu skaits 9. mēnesī: 30
// Dienu skaits 10. mēnesī: 31
// Dienu skaits 11. mēnesī: 30
// Dienu skaits 12. mēnesī: 31
// Visā gadā: 365 dienas
// BEIGAS
fn main() {
    for menesis in 1..=12 {
        let dienas = 31; // TODO: dienas izlemj match.
        println!("Dienu skaits {menesis}. mēnesī: {dienas}");
    }
    // TODO: saskaiti visu gadu.
}
