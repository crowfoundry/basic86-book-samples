fn main() {
    let mut gauche = "Laura";
    let mut droite = "Lina";
    let verre = gauche;
    gauche = droite;
    droite = verre;
    println!("gauche : {gauche}, droite : {droite}");
}
