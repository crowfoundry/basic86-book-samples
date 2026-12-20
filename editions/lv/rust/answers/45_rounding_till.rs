fn noapalot5(centi: u32) -> u32 {
    (centi + 2) / 5 * 5
}

fn main() {
    let grozi: [u32; 4] = [118, 241, 99, 300];
    let mut samaksats = 0;
    for kopa in grozi {
        let maksa = noapalot5(kopa);
        println!("{kopa} c -> jāmaksā {maksa} c");
        samaksats += maksa;
    }
    println!("Šodien samaksāts: {samaksats} c");
}
