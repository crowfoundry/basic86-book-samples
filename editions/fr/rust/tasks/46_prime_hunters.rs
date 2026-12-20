// DÉFI: Les chasseurs de nombres premiers
// POINTS: 30
// LIVRE: 37
// BUT: Lance quatre fils. Le fil 1 compte les nombres premiers de 1 à 1000,
// le fil 2 de 1001 à 2000, et ainsi de suite. main les attend avec join
// dans l'ordre, affiche chaque compte et le total.
// ATTENDU:
// Chasseur 1 : 168 premiers
// Chasseur 2 : 135 premiers
// Chasseur 3 : 127 premiers
// Chasseur 4 : 120 premiers
// Nombres premiers de 1 à 4000 : 550
// FIN
use std::thread;

fn est_premier(n: u32) -> bool {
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
    // Un seul fil pour 1 à 1000. TODO: quatre fils dans un Vec de poignées.
    let chasseur = thread::spawn(move || {
        let mut trouves = 0;
        for n in 1..=1000 {
            if est_premier(n) {
                trouves += 1;
            }
        }
        trouves
    });
    let trouves = chasseur.join().unwrap();
    println!("Chasseur 1 : {trouves} premiers");
}
