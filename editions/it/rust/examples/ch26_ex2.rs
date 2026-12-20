use std::io;

fn main() {
    println!("Quanti anni ha il cane?");
    let mut riga = String::new();
    io::stdin().read_line(&mut riga).unwrap();
    let eta: i32 = riga.trim().parse().unwrap();
    println!("In anni da cane fanno circa {}.",
        eta * 7);
}
