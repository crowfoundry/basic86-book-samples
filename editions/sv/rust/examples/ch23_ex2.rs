fn main() {
    let dag = 3;
    match dag {
        1 => println!("måndag"),
        2 => println!("tisdag"),
        3 => println!("onsdag"),
        4 => println!("torsdag"),
        5 => println!("fredag"),
        6 | 7 => println!("Helg!"),
        _ => println!("Det finns ingen dag {dag}."),
    }
}
