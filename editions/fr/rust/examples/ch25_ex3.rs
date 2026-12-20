fn main() {
    let phrase = String::from("Option sort dehors");
    let mut nombre = 0;
    for c in phrase.chars() {
        if c == 'o' {
            nombre += 1;
        }
    }
    println!("La lettre o apparaît {nombre} fois.");
}
