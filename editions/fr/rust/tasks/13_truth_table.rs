// DÉFI: La table de vérité
// POINTS: 10
// LIVRE: 14
// BUT: Affiche la table de && et || pour chaque paire de true et false,
// alignée comme la sortie attendue.
// ATTENDU:
// a     b     et    ou
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// FIN
fn main() {
    let t = true;
    let f = false;
    println!("a     b     et    ou");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: les trois autres rangées.
    println!("{f}", );
}
