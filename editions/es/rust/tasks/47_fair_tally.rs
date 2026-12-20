// RETO: El recuento justo
// PUNTOS: 30
// LIBRO: 38
// OBJETIVO: Cuatro hilos se reparten los números del 1 al 2000 (500 cada uno).
// Cada múltiplo de 7 se suma a un total compartido y cada múltiplo de 13
// a otro, los dos guardados en Arc<Mutex<...>>. Imprime los dos totales
// después del join.
// ESPERADO:
// Los múltiplos de 7 suman 285285
// Los múltiplos de 13 suman 153153
// FIN
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let sietes = Arc::new(Mutex::new(0));
    // TODO: un segundo total, cuatro hilos con clones, y los múltiplos de 13.
    let s = Arc::clone(&sietes);
    let ayudante = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut total = s.lock().unwrap();
                *total += n;
            }
        }
    });
    ayudante.join().unwrap();
    println!("Los múltiplos de 7 suman {}", *sietes.lock().unwrap());
}
