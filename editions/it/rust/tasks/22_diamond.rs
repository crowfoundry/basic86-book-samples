// MISSIONE: Il rombo
// PUNTI: 25
// LIBRO: 20
// OBIETTIVO: Disegna un rombo di stelle, alto 4 righe sopra e 3 sotto, con gli
// spazi davanti alle stelle.
// ATTESO:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// FINE
fn main() {
    let misura = 4;
    for riga in 1..=misura {
        // TODO: prima gli spazi, poi 2 * riga - 1 stelle.
        for _ in 0..riga {
            print!("*");
        }
        println!();
    }
}
