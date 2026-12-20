// DÉFI: Le plus grand des trois
// POINTS: 10
// LIVRE: 22
// BUT: Écris le_plus_grand(a, b, c), qui rend le plus grand de trois nombres,
// et affiche-le pour les trois exemples.
// ATTENDU:
// 9
// -2
// 7
// FIN
fn le_plus_grand(a: i32, b: i32, c: i32) -> i32 {
    // TODO: compare les trois.
    if a > b { a } else { b + c - c }
}

fn main() {
    println!("{}", le_plus_grand(3, 9, 4));
}
