fn avrunda5(cent: u32) -> u32 {
    (cent + 2) / 5 * 5
}

fn main() {
    let korgar: [u32; 4] = [118, 241, 99, 300];
    let mut betalt = 0;
    for totalt in korgar {
        let att_betala = avrunda5(totalt);
        println!("{totalt} c, betala {att_betala} c");
        betalt += att_betala;
    }
    println!("Betalt i dag: {betalt} c");
}
