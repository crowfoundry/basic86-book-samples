// DÉFI: Le crible des nombres premiers
// POINTS: 30
// LIVRE: 24
// BUT: Commence avec 101 valeurs true. Pour chaque n à partir de 2, tant que
// n * n <= 100, s'il vaut encore true, barre (mets à false) n*n, n*n+n,
// n*n+2n ... Affiche les nombres encore à true, puis combien il y en a.
// ATTENDU:
// 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
// 25 nombres premiers jusqu'à 100
// FIN
fn main() {
    let mut est_premier = [true; 101];
    est_premier[0] = false;
    est_premier[1] = false;
    // Ne barre que les multiples de 2. TODO: fais-le pour chaque n.
    let mut m = 4;
    while m <= 100 {
        est_premier[m] = false;
        m += 2;
    }
    for i in 0..est_premier.len() {
        if est_premier[i] {
            print!("{i} ");
        }
    }
    println!();
}
