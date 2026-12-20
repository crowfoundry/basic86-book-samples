fn carafes_necessaires(
    verres: i32, verres_par_carafe: i32,
) -> i32 {
    // on arrondit vers le haut : une carafe à moitié
    // pleine, c'est quand même une carafe à faire
    (verres + verres_par_carafe - 1)
        / verres_par_carafe
}

fn main() {
    let an_dernier = 42;
    let cette_annee =
        an_dernier + (an_dernier + 3) / 4;
    println!("Verres prévus : {cette_annee}");
    println!("Carafes à préparer : {}",
        carafes_necessaires(cette_annee, 8));
}
