// UPPGIFT: Romben
// POÄNG: 25
// BOK: 20
// MÅL: Rita en romb av stjärnor, 4 rader hög upptill och 3 under, med
// mellanslag framför stjärnorna.
// FÖRVÄNTAT:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// SLUT
fn main() {
    let storlek = 4;
    for rad in 1..=storlek {
        // TODO: mellanslag först, sedan 2 * rad - 1 stjärnor.
        for _ in 0..rad {
            print!("*");
        }
        println!();
    }
}
