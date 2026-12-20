fn arrotonda5(centesimi: u32) -> u32 {
    (centesimi + 2) / 5 * 5
}

fn main() {
    let cestini: [u32; 4] = [118, 241, 99, 300];
    let mut pagato = 0;
    for totale in cestini {
        let da_pagare = arrotonda5(totale);
        println!("{totale} c -> paghi {da_pagare} c");
        pagato += da_pagare;
    }
    println!("Pagato oggi: {pagato} c");
}
