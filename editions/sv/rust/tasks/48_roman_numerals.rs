// UPPGIFT: Romerska siffror
// POÄNG: 30
// BOK: 39
// MÅL: Skriv ut 1 till 20 med romerska siffror. Skriv en funktion som skriver
// ut en symbol så många gånger den får plats och lämnar tillbaka det som
// blir över.
// FÖRVÄNTAT:
// 1 = I
// 2 = II
// 3 = III
// 4 = IV
// 5 = V
// 6 = VI
// 7 = VII
// 8 = VIII
// 9 = IX
// 10 = X
// 11 = XI
// 12 = XII
// 13 = XIII
// 14 = XIV
// 15 = XV
// 16 = XVI
// 17 = XVII
// 18 = XVIII
// 19 = XIX
// 20 = XX
// SLUT
fn romerska(n: u32) {
    // TODO: X, IX, V, IV och I, största först.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romerska(n);
        println!();
    }
}
