// MISSIONE: Controlla il tentativo
// PUNTI: 10
// LIBRO: 21
// OBIETTIVO: Il numero segreto è 43. Controlla i tentativi 50, 25, 37, 44 e 43 e
// di' se sono troppo bassi, troppo alti o giusti.
// ATTESO:
// 50: troppo alto
// 25: troppo basso
// 37: troppo basso
// 44: troppo alto
// 43: giusto!
// FINE
fn controlla(tentativo: i32, segreto: i32) {
    // TODO: tre risposte, non una.
    println!("{tentativo}: {}", tentativo == segreto);
}

fn main() {
    let segreto = 43;
    controlla(50, segreto);
}
