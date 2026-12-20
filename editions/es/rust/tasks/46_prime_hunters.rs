// RETO: Cazadores de primos
// PUNTOS: 30
// LIBRO: 37
// OBJETIVO: Lanza cuatro hilos. El hilo 1 cuenta los primos del 1 al 1000, el hilo
// 2 del 1001 al 2000, y así sucesivamente. main los espera en orden con
// join, imprime cada recuento y el total.
// ESPERADO:
// Cazador 1: 168 primos
// Cazador 2: 135 primos
// Cazador 3: 127 primos
// Cazador 4: 120 primos
// Primos del 1 al 4000: 550
// FIN
use std::thread;

fn es_primo(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    // Un hilo para el 1 al 1000. TODO: cuatro hilos en un Vec de asas.
    let cazador = thread::spawn(move || {
        let mut encontrados = 0;
        for n in 1..=1000 {
            if es_primo(n) {
                encontrados += 1;
            }
        }
        encontrados
    });
    let encontrados = cazador.join().unwrap();
    println!("Cazador 1: {encontrados} primos");
}
