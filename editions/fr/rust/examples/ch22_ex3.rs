fn biscuits_du_jour(jour: i32) -> i32 {
    if jour == 6 || jour == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut semaine = 0;
    for jour in 1..=7 {
        semaine += biscuits_du_jour(jour);
    }
    println!("Biscuits en une semaine : {semaine}");
}
