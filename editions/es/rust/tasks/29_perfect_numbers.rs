// RETO: Números perfectos, rápido
// PUNTOS: 30
// LIBRO: 22
// OBJETIVO: Encuentra todos los números perfectos menores que 10000. Probar todos
// los divisores agota el combustible: los divisores van por parejas, así
// que prueba solo mientras d * d <= n.
// ESPERADO:
// 6 es perfecto
// 28 es perfecto
// 496 es perfecto
// 8128 es perfecto
// FIN
fn suma_divisores(n: u32) -> u32 {
    let mut suma = 0;
    for d in 1..n {
        if n % d == 0 {
            suma += d;
        }
    }
    suma
}

fn main() {
    // Esto funciona, pero es demasiado lento para el ZM-801. Haz más rápida suma_divisores.
    for n in 2..10000 {
        if suma_divisores(n) == n {
            println!("{n} es perfecto");
        }
    }
}
