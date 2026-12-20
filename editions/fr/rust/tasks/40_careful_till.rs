// DÉFI: La caisse prudente
// POINTS: 30
// LIVRE: 32
// BUT: Lis six lignes. Analyse chacune avec parse::<u32>() et match : ajoute
// les bons prix à un Vec, et signale les mauvaises lignes avec leur
// raison. Puis affiche le nombre et le total, et le prix le plus cher
// donné par une fonction qui rend Option<u32>. TESTER apporte sa propre
// entrée.
// ENTRÉE:
// 120
// 8O
// 240
//
// -5
// 99
// FIN
// ATTENDU:
// Ligne 2 : "8O" n'est pas un prix (invalid digit found in string)
// Ligne 4 : "" n'est pas un prix (cannot parse integer from empty string)
// Ligne 5 : "-5" n'est pas un prix (invalid digit found in string)
// 3 prix, total 459 c
// Le plus cher : 240 c
// FIN
use std::io;

// TODO: fn le_plus_cher(liste_prix: &Vec<u32>) -> Option<u32>

fn main() {
    let mut liste_prix: Vec<u32> = Vec::new();
    for n in 1..=6 {
        let mut ligne = String::new();
        io::stdin().read_line(&mut ligne).unwrap();
        let p: u32 = ligne.trim().parse().unwrap(); // TODO: un match à la place
        println!("Ligne {n} : {p}");
        liste_prix.push(p);
    }
    println!("{} prix", liste_prix.len());
}
