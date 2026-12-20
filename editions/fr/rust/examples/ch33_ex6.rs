fn nom_du_jour(n: u32) -> &'static str {
    match n {
        1 => "lundi",
        2 => "mardi",
        3 => "mercredi",
        _ => "un autre jour",
    }
}

fn main() {
    println!("Le club, c'est le {}.", nom_du_jour(3));
}
