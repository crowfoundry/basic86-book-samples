fn main() {
    let texte = String::from(
        "Option poursuit le facteur le mardi",
    );
    let mut lettres = 0;
    let mut voyelles = 0;
    let mut mots = 0;
    let mut initiales = String::new();
    let mut nouveau_mot = true;
    for c in texte.chars() {
        if c == ' ' {
            nouveau_mot = true;
        } else {
            lettres += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'O'
            {
                voyelles += 1;
            }
            if nouveau_mot {
                mots += 1;
                initiales.push(c);
                nouveau_mot = false;
            }
        }
    }
    println!("Texte : {texte}");
    println!("Lettres : {lettres}");
    println!("Voyelles : {voyelles}");
    println!("Mots : {mots}");
    println!("Initiales : {initiales}");
}
