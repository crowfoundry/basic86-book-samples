// DÉFI: Les chiffres romains
// POINTS: 30
// LIVRE: 39
// BUT: Affiche 1 à 20 en chiffres romains. Écris une fonction qui affiche un
// symbole autant de fois qu'il rentre et rend ce qui reste.
// ATTENDU:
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
// FIN
fn romain(n: u32) {
    // TODO: X, IX, V, IV et I, le plus grand d'abord.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romain(n);
        println!();
    }
}
