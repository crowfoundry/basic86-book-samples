fn main() {
    let diena = 3;
    match diena {
        1 => println!("Pirmdiena"),
        2 => println!("Otrdiena"),
        3 => println!("Trešdiena"),
        4 => println!("Ceturtdiena"),
        5 => println!("Piektdiena"),
        6 | 7 => println!("Nedēļas nogale!"),
        _ => println!("Tādas dienas nav: {diena}."),
    }
}
