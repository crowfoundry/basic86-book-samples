// DÉFI: Le vérificateur de devinettes
// POINTS: 10
// LIVRE: 21
// BUT: Le nombre secret est 43. Vérifie les essais 50, 25, 37, 44 et 43, et
// dis trop petit, trop grand ou trouvé.
// ATTENDU:
// 50 : trop grand
// 25 : trop petit
// 37 : trop petit
// 44 : trop grand
// 43 : trouvé !
// FIN
fn verifier(essai: i32, secret: i32) {
    // TODO: trois réponses, pas une seule.
    println!("{essai} : {}", essai == secret);
}

fn main() {
    let secret = 43;
    verifier(50, secret);
}
