// DÉFI: Les années bissextiles
// POINTS: 15
// LIVRE: 22
// BUT: Affiche toutes les années bissextiles de 1984 à 2028 sur une ligne,
// puis combien il y en a. Une année est bissextile si elle se divise par
// 4 mais pas par 100, ou si elle se divise par 400.
// ATTENDU:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
// 12 années bissextiles
// FIN
fn est_bissextile(annee: i32) -> bool {
    // TODO: utilise la règle complète.
    annee % 4 == 0
}

fn main() {
    println!("{}", est_bissextile(2000));
}
