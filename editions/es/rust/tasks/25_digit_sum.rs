// RETO: Suma de dígitos
// PUNTOS: 15
// LIBRO: 22
// OBJETIVO: Suma los dígitos de 1986, 2026 y 99999. Pista: n % 10 es el último
// dígito y n / 10 lo quita.
// ESPERADO:
// 1986: 24
// 2026: 10
// 99999: 45
// FIN
fn suma_digitos(inicio: u32) -> u32 {
    let n = inicio;
    // TODO: da vueltas mientras n > 0, sumando cada vez el último dígito.
    n % 10
}

fn main() {
    println!("1986: {}", suma_digitos(1986));
}
