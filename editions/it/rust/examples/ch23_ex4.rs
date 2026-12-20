fn main() {
    let punti = 73;
    let voto = match punti {
        90..=100 => 'O',
        75..=89 => 'B',
        50..=74 => 'S',
        0..=49 => 'I',
        _ => '?',
    };
    println!("{punti} punti: giudizio {voto}");
}
