fn afficher_partie(
    valeur: u32,
    unite: u32,
    symbole: &str,
) -> u32 {
    let mut reste = valeur;
    while reste >= unite {
        print!("{symbole}");
        reste -= unite;
    }
    reste
}

fn romain(n: u32) {
    let mut reste = n;
    reste = afficher_partie(reste, 10, "X");
    reste = afficher_partie(reste, 9, "IX");
    reste = afficher_partie(reste, 5, "V");
    reste = afficher_partie(reste, 4, "IV");
    afficher_partie(reste, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        romain(n);
        println!();
    }
}
