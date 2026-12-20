// UZDEVUMS: Veikala kase
// PUNKTI: 25
// GRĀMATA: 26
// MĒRĶIS: Ievades pirmā rinda pasaka, cik cenu sekos. Nolasi katru cenu un
// izvadi katru preci, tad kopsummu, dārgāko preci un vidējo cenu
// (veselos centos). TESTĒT izmanto savas piecas cenas.
// IEVADE:
// 5
// 120
// 85
// 240
// 60
// 99
// BEIGAS
// SAGAIDĀMS:
// 1. prece: 120 c
// 2. prece: 85 c
// 3. prece: 240 c
// 4. prece: 60 c
// 5. prece: 99 c
// Kopā: 604 c
// Dārgākā: 240 c
// Vidēji: 120 c
// BEIGAS
use std::io;

fn main() {
    let mut rindina = String::new();
    io::stdin().read_line(&mut rindina).unwrap();
    let skaits: u32 = rindina.trim().parse().unwrap();
    println!("Preču skaits: {skaits}");
    // TODO: nolasi tik cenu, cik rāda skaits, pa vienai rindā, un saskaiti tās.
}
