fn main() {
    let tag = 3;
    match tag {
        1 => println!("Montag"),
        2 => println!("Dienstag"),
        3 => println!("Mittwoch"),
        4 => println!("Donnerstag"),
        5 => println!("Freitag"),
        6 | 7 => println!("Wochenende!"),
        _ => println!("Tag {tag} gibt es nicht."),
    }
}
