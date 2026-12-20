fn ar_skottar(ar: i32) -> bool {
    (ar % 4 == 0 && ar % 100 != 0)
        || ar % 400 == 0
}

fn main() {
    let mut antal = 0;
    for ar in 1984..=2028 {
        if ar_skottar(ar) {
            print!("{ar} ");
            antal += 1;
        }
    }
    println!();
    println!("{antal} skottår");
}
