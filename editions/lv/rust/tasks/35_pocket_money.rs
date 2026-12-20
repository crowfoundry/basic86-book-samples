// UZDEVUMS: Kabatas naudas konts
// PUNKTI: 25
// GRĀMATA: 27
// MĒRĶIS: Pieraksti kontā piecas izmaiņas ar pierakstit(), tad izvadi konta
// pārskatu: katru izmaiņu kā ienākumu vai tēriņu, cik kopā iztērēts,
// lielāko tēriņu un atlikumu.
// SAGAIDĀMS:
// Konta īpašnieks: Oskars, sākumā 500 c
// 1. ienāk 200 c
// 2. izdod 150 c
// 3. izdod 80 c
// 4. ienāk 200 c
// 5. izdod 320 c
// Iztērēts 550 c, lielākais tēriņš 320 c
// Atlikums: 350 c
// BEIGAS
struct Konts {
    ipasnieks: String,
    atlikums: i32,
    vesture: Vec<i32>,
}

fn pierakstit(konts: Konts, izmaina: i32) -> Konts {
    let mut kartite = konts;
    kartite.atlikums += izmaina;
    // TODO: pieraksti izmaiņu arī vēsturē.
    kartite
}

fn main() {
    let mut konts = Konts {
        ipasnieks: String::from("Oskars"),
        atlikums: 500,
        vesture: Vec::new(),
    };
    konts = pierakstit(konts, 200);
    // TODO: tad -150, -80, 200 un -320, un pārskats.
    println!("Konta īpašnieks: {}, sākumā 500 c", konts.ipasnieks);
    println!("Atlikums: {} c", konts.atlikums);
}
