// UPPGIFT: Fickpengakontot
// POÄNG: 25
// BOK: 27
// MÅL: Bokför de fem ändringarna med bokfor(), och skriv sedan ut ett
// kontoutdrag: varje ändring som in eller ut, hur mycket som spenderats
// totalt, den största utgiften och saldot.
// FÖRVÄNTAT:
// Oskars konto, startade med 500 c
// 1. in 200 c
// 2. ut 150 c
// 3. ut 80 c
// 4. in 200 c
// 5. ut 320 c
// Spenderat: 550 c, störst: 320 c
// Saldo: 350 c
// SLUT
struct Konto {
    agare: String,
    saldo: i32,
    historik: Vec<i32>,
}

fn bokfor(konto: Konto, andring: i32) -> Konto {
    let mut kort = konto;
    kort.saldo += andring;
    // TODO: kom ihåg ändringen i historik.
    kort
}

fn main() {
    let mut konto = Konto {
        agare: String::from("Oskar"),
        saldo: 500,
        historik: Vec::new(),
    };
    konto = bokfor(konto, 200);
    // TODO: sedan -150, -80, 200 och -320, och kontoutdraget.
    println!("{}s konto, startade med 500 c", konto.agare);
    println!("Saldo: {} c", konto.saldo);
}
