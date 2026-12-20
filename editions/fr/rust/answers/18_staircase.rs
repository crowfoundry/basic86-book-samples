fn main() {
    let sommet = 20;
    let mut etape = 0;
    let mut sauts = 0;
    loop {
        etape += 3;
        if etape == 9 {
            println!("Marche 9 cassée, saute encore");
            continue;
        }
        sauts += 1;
        if etape >= sommet {
            println!("En haut à la marche {etape}");
            break;
        }
        println!("Saut {sauts} : marche {etape}");
    }
    println!("{sauts} sauts");
}
