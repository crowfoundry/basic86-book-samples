fn main() {
    let avis =
        String::from("Club : vendredi, 18 heures");
    let laura_lit = &avis;
    let oskar_lit = &avis;
    let gus_lit = &avis;
    println!("{laura_lit}");
    println!("{} octets pour Oskar",
        oskar_lit.len());
    println!("Gus dit : {gus_lit} !");
}
