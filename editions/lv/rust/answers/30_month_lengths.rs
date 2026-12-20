fn main() {
    let mut gads = 0;
    for menesis in 1..=12 {
        let dienas = match menesis {
            2 => 28,
            4 | 6 | 9 | 11 => 30,
            _ => 31,
        };
        println!(
            "Dienu skaits {menesis}. mēnesī: {dienas}"
        );
        gads += dienas;
    }
    println!("Visā gadā: {gads} dienas");
}
