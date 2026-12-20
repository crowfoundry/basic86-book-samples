// RETO: Números romanos
// PUNTOS: 30
// LIBRO: 39
// OBJETIVO: Imprime del 1 al 20 en números romanos. Escribe una función que
// imprima un símbolo tantas veces como quepa y devuelva lo que queda.
// ESPERADO:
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
fn romano(n: u32) {
    // TODO: X, IX, V, IV e I, el más grande primero.
    print!("{n}");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romano(n);
        println!();
    }
}
