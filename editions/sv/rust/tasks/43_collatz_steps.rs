// UPPGIFT: Collatzstegen
// POÄNG: 20
// BOK: 35
// MÅL: Räkna stegen till 1: halvera jämna tal och gör udda tal till 3 x n +
// 1. Skriv ut stegen för 6 och för 27.
// FÖRVÄNTAT:
// 6 behöver 8 steg
// 27 behöver 111 steg
// SLUT
fn stegen(borjan: u64) -> u64 {
    let n = borjan;
    // TODO: loopa tills n är 1 och räkna stegen.
    n - borjan
}

fn main() {
    println!("6 behöver {} steg", stegen(6));
}
