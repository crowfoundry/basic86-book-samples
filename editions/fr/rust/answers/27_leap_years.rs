fn est_bissextile(annee: i32) -> bool {
    (annee % 4 == 0 && annee % 100 != 0)
        || annee % 400 == 0
}

fn main() {
    let mut nombre = 0;
    for annee in 1984..=2028 {
        if est_bissextile(annee) {
            print!("{annee} ");
            nombre += 1;
        }
    }
    println!();
    println!("{nombre} années bissextiles");
}
