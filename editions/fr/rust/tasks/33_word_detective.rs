// DÉFI: Le détective des mots
// POINTS: 20
// LIVRE: 25
// BUT: Étudie la phrase un char à la fois : compte les lettres (pas les
// espaces), les voyelles (a e i o u, et le O majuscule) et les mots, et
// construis une String avec la première lettre de chaque mot.
// ATTENDU:
// Texte : Option poursuit le facteur le mardi
// Lettres : 30
// Voyelles : 14
// Mots : 6
// Initiales : Oplflm
// FIN
fn main() {
    let texte = String::from("Option poursuit le facteur le mardi");
    let mut lettres = 0;
    for c in texte.chars() {
        if c != ' ' {
            lettres += 1;
        }
    }
    println!("Texte : {texte}");
    println!("Lettres : {lettres}");
    // TODO: les voyelles, les mots et la String des initiales.
}
