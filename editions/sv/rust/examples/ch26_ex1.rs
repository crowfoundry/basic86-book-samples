use std::io;

fn main() {
    println!("Vad heter du?");
    let mut namn = String::new();
    io::stdin().read_line(&mut namn).unwrap();
    println!("Hej, {}!", namn.trim());
}
