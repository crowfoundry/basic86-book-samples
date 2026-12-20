// AUFGABE: Römische Zahlen
// PUNKTE: 30
// BUCH: 39
// ZIEL: Gib 1 bis 20 in römischen Zahlen aus. Schreib eine Funktion, die ein
// Zeichen so oft ausgibt, wie es hineinpasst, und zurückgibt, was übrig
// bleibt.
// ERWARTET:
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
// ENDE
fn roemisch(n: u32) {
    // TODO: X, IX, V, IV und I, das größte zuerst.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        roemisch(n);
        println!();
    }
}
