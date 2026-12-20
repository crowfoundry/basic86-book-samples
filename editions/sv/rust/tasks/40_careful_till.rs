// UPPGIFT: Den noggranna kassan
// POÄNG: 30
// BOK: 32
// MÅL: Läs in sex rader. Gör om varje rad med parse::<u32>() och använd
// match: lägg de bra priserna i en Vec och rapportera de felaktiga
// raderna med orsaken. Skriv sedan ut antalet och summan, och det
// dyraste priset från en funktion som lämnar tillbaka Option<u32>. TESTA
// har med sig egen indata.
// INDATA:
// 120
// 8O
// 240
//
// -5
// 99
// SLUT
// FÖRVÄNTAT:
// Rad 2: "8O" är inget pris (invalid digit found in string)
// Rad 4: "" är inget pris (cannot parse integer from empty string)
// Rad 5: "-5" är inget pris (invalid digit found in string)
// 3 priser, totalt 459 c
// Dyrast: 240 c
// SLUT
use std::io;

// TODO: fn dyrast(priser: &Vec<u32>) -> Option<u32>

fn main() {
    let mut priser: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut textrad = String::new();
        io::stdin().read_line(&mut textrad).unwrap();
        let p: u32 = textrad.trim().parse().unwrap(); // TODO: match i stället
        println!("Rad {n}: {p}");
        priser.push(p);
    }
    println!("{} priser", priser.len());
}
