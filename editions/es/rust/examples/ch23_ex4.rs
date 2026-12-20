fn main() {
    let puntos = 73;
    let nota = match puntos {
        90..=100 => 'A',
        75..=89 => 'B',
        50..=74 => 'C',
        0..=49 => 'D',
        _ => '?',
    };
    println!("{puntos} puntos: nota {nota}");
}
