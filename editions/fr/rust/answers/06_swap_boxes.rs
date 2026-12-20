fn main() {
    let mut gauche = "Laura";
    let mut droite = "Oskar";
    println!("Avant : {gauche} | {droite}");
    let reserve = gauche;
    gauche = droite;
    droite = reserve;
    println!("Après : {gauche} | {droite}");
}
