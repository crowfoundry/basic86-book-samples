// Affiche la banderole d'étoiles du club.
// La largeur dépend de la place disponible
// dans la fenêtre du club.
fn banniere(largeur: i32) {
    for _ in 0..largeur {
        print!("*");
    }
    println!(); /* fin de la ligne */
}

fn main() {
    banniere(9); // 9 tient dans la fenêtre du club
    // coupé : trop large pour l'écran du ZM-801
    // banniere(80);
}
