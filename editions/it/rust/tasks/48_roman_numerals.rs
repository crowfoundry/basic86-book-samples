// MISSIONE: Numeri romani
// PUNTI: 30
// LIBRO: 39
// OBIETTIVO: Stampa i numeri da 1 a 20 in numeri romani. Scrivi una funzione che
// stampa un simbolo tante volte quante ci sta e restituisce quello che
// resta.
// ATTESO:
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
// FINE
fn romano(n: u32) {
    // TODO: X, IX, V, IV e I, prima il più grande.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romano(n);
        println!();
    }
}
