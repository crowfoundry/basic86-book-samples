fn ge_mynt(belopp: u32, mynt: u32) -> u32 {
    let antal = belopp / mynt;
    if antal > 0 {
        println!("  {antal} x {mynt} c");
    }
    belopp % mynt
}

fn main() {
    let pris = 60;
    let betalt = 200;
    let mut vaxel = betalt - pris;
    println!("Växel: {vaxel} c");
    vaxel = ge_mynt(vaxel, 100);
    vaxel = ge_mynt(vaxel, 50);
    vaxel = ge_mynt(vaxel, 20);
    vaxel = ge_mynt(vaxel, 10);
    println!("Kvar: {vaxel} c");
}
