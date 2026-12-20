fn tagesname(n: u32) -> &'static str {
    match n {
        1 => "Montag",
        2 => "Dienstag",
        3 => "Mittwoch",
        _ => "ein anderer Tag",
    }
}

fn main() {
    println!("Clubtag ist {}.", tagesname(3));
}
