fn main() {
    let giorno = 3;
    match giorno {
        1 => println!("Lunedì"),
        2 => println!("Martedì"),
        3 => println!("Mercoledì"),
        4 => println!("Giovedì"),
        5 => println!("Venerdì"),
        6 | 7 => println!("Il fine settimana!"),
        _ => println!("Non c'è un giorno {giorno}."),
    }
}
