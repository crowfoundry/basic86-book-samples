fn main() {
    let il_pleut = true;
    let venteux = false;
    let temperature = 6;
    let option_eveille = true;
    if !option_eveille {
        println!("Laisse-le dormir.");
    } else if il_pleut && venteux {
        println!("Petit tour du pâté de maisons.");
    } else if il_pleut || temperature < 5 {
        println!(
            "Promenade avec parapluie et manteau."
        );
    } else {
        println!("Longue promenade jusqu'au parc.");
    }
    let beau_temps =
        !il_pleut && !venteux && temperature >= 10;
    println!("Plage aujourd'hui : {beau_temps}");
}
