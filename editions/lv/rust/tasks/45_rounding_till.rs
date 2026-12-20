// UZDEVUMS: Kase, kas noapaļo
// PUNKTI: 15
// GRĀMATA: 36
// MĒRĶIS: Maiznīcā nav 1 un 2 centu monētu, tāpēc kase katru summu noapaļo līdz
// tuvākajiem 5 centiem. Pabeidz noapalot5() un saskaiti, cik samaksāts
// par visiem četriem groziem.
// SAGAIDĀMS:
// 118 c -> jāmaksā 120 c
// 241 c -> jāmaksā 240 c
// 99 c -> jāmaksā 100 c
// 300 c -> jāmaksā 300 c
// Šodien samaksāts: 760 c
// BEIGAS
fn noapalot5(centi: u32) -> u32 {
    // TODO: noapaļo līdz tuvākajiem 5 centiem (2 uz leju, 3 uz augšu).
    centi
}

fn main() {
    let grozi: [u32; 4] = [118, 241, 99, 300];
    for kopa in grozi {
        let maksa = noapalot5(kopa);
        println!("{kopa} c -> jāmaksā {maksa} c");
    }
    // TODO: saskaiti samaksāto un izvadi pēdējo rindu.
}
