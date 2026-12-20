// MISSIONE: La scala rotta
// PUNTI: 20
// LIBRO: 18
// OBIETTIVO: Sali 20 gradini tre alla volta con loop. Il gradino 9 è rotto: saltalo
// con continue. Fermati con break quando arrivi in cima e conta i salti.
// ATTESO:
// Salto 1: gradino 3
// Salto 2: gradino 6
// Gradino 9 rotto, salta ancora
// Salto 3: gradino 12
// Salto 4: gradino 15
// Salto 5: gradino 18
// In cima al gradino 21
// 6 salti
// FINE
fn main() {
    let massimo = 20;
    let mut passo = 0;
    loop {
        passo += 3;
        // TODO: salta il gradino 9, conta i salti, fermati in cima.
        if passo >= massimo {
            break;
        }
    }
    println!("{passo}");
}
