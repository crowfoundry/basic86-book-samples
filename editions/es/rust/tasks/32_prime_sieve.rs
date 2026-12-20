// RETO: La criba de primos
// PUNTOS: 30
// LIBRO: 24
// OBJETIVO: Empieza con 101 valores true. Para cada n desde 2, mientras n * n <=
// 100, si sigue siendo true, tacha (pon a false) n*n, n*n+n, n*n+2n...
// Imprime los números que siguen en true y luego cuántos son.
// ESPERADO:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
// 25 primos hasta 100
// FIN
fn main() {
    let mut es_primo = [true; 101];
    es_primo[0] = false;
    es_primo[1] = false;
    // Solo tacha los múltiplos de 2. TODO: hazlo para cada n.
    let mut m = 4;
    while m <= 100 {
        es_primo[m] = false;
        m += 2;
    }
    for i in 0..es_primo.len() {
        if es_primo[i] {
            print!("{i} ");
        }
    }
    println!();
}
