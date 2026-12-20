fn nome_giorno(n: u32) -> &'static str {
    match n {
        1 => "lunedì",
        2 => "martedì",
        3 => "mercoledì",
        _ => "un altro giorno",
    }
}

fn main() {
    println!("Il giorno scelto è {}.",
        nome_giorno(3));
}
