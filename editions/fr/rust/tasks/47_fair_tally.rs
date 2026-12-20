// DÉFI: Le décompte équitable
// POINTS: 30
// LIVRE: 38
// BUT: Quatre fils se partagent les nombres de 1 à 2000 (500 chacun). Chaque
// multiple de 7 s'ajoute à un total partagé, et chaque multiple de 13 à
// un autre, tous deux gardés dans Arc<Mutex<...>>. Affiche les deux
// totaux après les join.
// ATTENDU:
// La somme des multiples de 7 : 285285
// La somme des multiples de 13 : 153153
// FIN
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let multiples7 = Arc::new(Mutex::new(0));
    // TODO: un deuxième total, quatre fils avec des clones, et les multiples de 13.
    let s = Arc::clone(&multiples7);
    let aide = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut total = s.lock().unwrap();
                *total += n;
            }
        }
    });
    aide.join().unwrap();
    println!("La somme des multiples de 7 : {}", *multiples7.lock().unwrap());
}
