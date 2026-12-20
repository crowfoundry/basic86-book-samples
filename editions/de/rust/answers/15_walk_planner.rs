fn main() {
    let regnet = true;
    let windig = false;
    let temperatur = 6;
    let option_wach = true;
    if !option_wach {
        println!("Lass ihn schlafen.");
    } else if regnet && windig {
        println!("Kurze Runde um den Block.");
    } else if regnet || temperatur < 5 {
        println!("Gassi mit Schirm und Mantel.");
    } else {
        println!("Große Runde bis zum Park.");
    }
    let guter_tag =
        !regnet && !windig && temperatur >= 10;
    println!("Guter Tag für den Strand: {guter_tag}");
}
