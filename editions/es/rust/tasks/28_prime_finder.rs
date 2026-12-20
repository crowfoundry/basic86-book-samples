// RETO: Buscador de primos
// PUNTOS: 20
// LIBRO: 22
// OBJETIVO: Imprime en una línea todos los números primos del 1 al 50. Un primo
// solo se divide entre 1 y entre sí mismo.
// ESPERADO:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
// FIN
fn es_primo(n: u32) -> bool {
    // TODO: prueba divisores desde 2 mientras d * d <= n.
    n > 1
}

fn main() {
    for n in 1..=10 {
        if es_primo(n) {
            print!("{n} ");
        }
    }
    println!();
}
