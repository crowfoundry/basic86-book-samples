fn dagens_namn(n: u32) -> &'static str {
    match n {
        1 => "måndag",
        2 => "tisdag",
        3 => "onsdag",
        _ => "en annan dag",
    }
}

fn main() {
    println!("Klubbdagen är {}.", dagens_namn(3));
}
