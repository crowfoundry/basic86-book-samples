use std::io;

fn main() {
    let mut gesamt = 0;
    for tag in 1..=3 {
        let mut zeile = String::new();
        io::stdin().read_line(&mut zeile).unwrap();
        let kekse: i32 =
            zeile.trim().parse().unwrap();
        println!("Tag {tag}: {kekse} Kekse");
        gesamt += kekse;
    }
    println!("Zusammen: {gesamt}");
}
