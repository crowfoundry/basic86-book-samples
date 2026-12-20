// UPPGIFT: Växelautomaten
// POÄNG: 20
// BOK: 35
// MÅL: Ge 87 cent med så få mynt som möjligt (50, 20, 10, 5, 2, 1). Skriv
// bara ut mynten som används, och sedan vad som är kvar.
// FÖRVÄNTAT:
// 1 x 50 cent
// 1 x 20 cent
// 1 x 10 cent
// 1 x 5 cent
// 1 x 2 cent
// kvar: 0
// SLUT
fn ge(belopp: u32, mynt: u32) -> u32 {
    let antal = belopp / mynt;
    println!("{antal} x {mynt} cent");
    belopp % mynt
}

fn main() {
    let mut kvar = 87;
    kvar = ge(kvar, 50);
    println!("kvar: {kvar}");
}
