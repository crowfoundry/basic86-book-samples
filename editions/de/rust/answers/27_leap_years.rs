fn ist_schaltjahr(jahr: i32) -> bool {
    (jahr % 4 == 0 && jahr % 100 != 0)
        || jahr % 400 == 0
}

fn main() {
    let mut anzahl = 0;
    for jahr in 1984..=2028 {
        if ist_schaltjahr(jahr) {
            print!("{jahr} ");
            anzahl += 1;
        }
    }
    println!();
    println!("{anzahl} Schaltjahre");
}
