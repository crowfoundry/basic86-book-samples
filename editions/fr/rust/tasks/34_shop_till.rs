// DÉFI: La caisse du magasin
// POINTS: 25
// LIVRE: 26
// BUT: La première ligne d'entrée dit combien de prix suivent. Lis chaque
// prix, affiche chaque article, puis le total, l'article le plus cher et
// la moyenne (en centimes entiers). TESTER apporte ses propres cinq
// prix.
// ENTRÉE:
// 5
// 120
// 85
// 240
// 60
// 99
// FIN
// ATTENDU:
// Article 1 : 120 c
// Article 2 : 85 c
// Article 3 : 240 c
// Article 4 : 60 c
// Article 5 : 99 c
// Total : 604 c
// Le plus cher : 240 c
// Moyenne : 120 c
// FIN
use std::io;

fn main() {
    let mut ligne = String::new();
    io::stdin().read_line(&mut ligne).unwrap();
    let nombre: u32 = ligne.trim().parse().unwrap();
    println!("{nombre} articles");
    // TODO: lis nombre prix, un par ligne, et additionne-les.
}
