struct Stand {
    verres: u32,
    caisse: u32,
    vendus: u32,
}

fn vendre(stand: &mut Stand, voulu: u32, prix: u32) {
    if voulu <= stand.verres {
        stand.verres -= voulu;
        stand.caisse += voulu * prix;
        stand.vendus += voulu;
        println!("Vendu : {voulu} verres");
    } else {
        println!(
            "Reste {} verres, pas assez pour {voulu}",
            stand.verres
        );
    }
}

fn regarnir(
    stand: &mut Stand,
    verres: u32,
    cout: u32,
) {
    if cout <= stand.caisse {
        stand.verres += verres;
        stand.caisse -= cout;
        println!(
            "Racheté : {verres} verres pour {cout} c"
        );
    } else {
        println!("Pas assez d'argent pour racheter");
    }
}

fn main() {
    let mut stand = Stand {
        verres: 10,
        caisse: 0,
        vendus: 0,
    };
    vendre(&mut stand, 4, 50);
    vendre(&mut stand, 3, 50);
    vendre(&mut stand, 5, 50);
    regarnir(&mut stand, 12, 400);
    regarnir(&mut stand, 12, 300);
    vendre(&mut stand, 5, 50);
    vendre(&mut stand, 6, 50);
    println!("Verres restants : {}", stand.verres);
    println!("Verres vendus : {}", stand.vendus);
    println!("Caisse : {} c", stand.caisse);
}
