fn ge(belopp: u32, mynt: u32) -> u32 {
    let antal = belopp / mynt;
    if antal > 0 {
        println!("{antal} x {mynt} cent");
    }
    belopp % mynt
}

fn main() {
    let mut kvar = 87;
    kvar = ge(kvar, 50);
    kvar = ge(kvar, 20);
    kvar = ge(kvar, 10);
    kvar = ge(kvar, 5);
    kvar = ge(kvar, 2);
    kvar = ge(kvar, 1);
    println!("kvar: {kvar}");
}
