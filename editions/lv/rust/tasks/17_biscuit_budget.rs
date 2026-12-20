// UZDEVUMS: Cepumu budžets
// PUNKTI: 10
// GRĀMATA: 17
// MĒRĶIS: Opcijai ir 10 cepumu, un viņa apēd 3 dienā. Kamēr cepumu pietiek
// veselai dienai, pēc katras dienas izvadi, cik palicis, un beigās
// rindiņu par to, kas paliek brīvdienām.
// SAGAIDĀMS:
// 1. diena: paciņā vēl 7
// 2. diena: paciņā vēl 4
// 3. diena: paciņā vēl 1
// Brīvdienām Opcijai paliek cepumi: 1.
// BEIGAS
fn main() {
    let mut cepumi = 10;
    let dienas_deva = 3;
    // TODO: atkārto, kamēr cepumu pietiek veselai dienai.
    cepumi -= dienas_deva;
    println!("1. diena: paciņā vēl {cepumi}");
}
