fn main() {
    let ord = String::from("Option sover ofta");
    let mut antal = 0;
    for c in ord.chars() {
        if c == 'o' {
            antal += 1;
        }
    }
    println!("Bokstaven o finns {antal} gånger.");
}
