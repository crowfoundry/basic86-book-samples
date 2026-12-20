// DÉFI: Le losange
// POINTS: 25
// LIVRE: 20
// BUT: Dessine un losange d'étoiles, 4 rangées de haut au-dessus et 3 en
// dessous, avec des espaces devant les étoiles.
// ATTENDU:
//    *
//   ***
//  *****
// *******
//  *****
//   ***
//    *
// FIN
fn main() {
    let taille = 4;
    for rangee in 1..=taille {
        // TODO: d'abord les espaces, puis 2 * rangee - 1 étoiles.
        for _ in 0..rangee {
            print!("*");
        }
        println!();
    }
}
