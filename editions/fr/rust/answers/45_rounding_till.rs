fn arrondi5(centimes: u32) -> u32 {
    (centimes + 2) / 5 * 5
}

fn main() {
    let paniers: [u32; 4] = [118, 241, 99, 300];
    let mut paye = 0;
    for total in paniers {
        let a_payer = arrondi5(total);
        println!("{total} c -> à payer {a_payer} c");
        paye += a_payer;
    }
    println!("Payé aujourd'hui : {paye} c");
}
