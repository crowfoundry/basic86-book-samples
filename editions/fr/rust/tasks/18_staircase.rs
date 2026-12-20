// DÉFI: L'escalier cassé
// POINTS: 20
// LIVRE: 18
// BUT: Monte 20 marches trois par trois avec loop. La marche 9 est cassée :
// saute-la avec continue. Arrête-toi avec break quand tu arrives en haut
// et compte les sauts.
// ATTENDU:
// Saut 1 : marche 3
// Saut 2 : marche 6
// Marche 9 cassée, saute encore
// Saut 3 : marche 12
// Saut 4 : marche 15
// Saut 5 : marche 18
// En haut à la marche 21
// 6 sauts
// FIN
fn main() {
    let sommet = 20;
    let mut etape = 0;
    loop {
        etape += 3;
        // TODO: saute la marche 9, compte les sauts, arrête-toi en haut.
        if etape >= sommet {
            break;
        }
    }
    println!("{etape}");
}
