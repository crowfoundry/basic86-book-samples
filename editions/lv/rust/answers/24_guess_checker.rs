fn parbaudit(minejums: i32, noslepums: i32) {
    if minejums < noslepums {
        println!("{minejums}: par maz");
    } else if minejums > noslepums {
        println!("{minejums}: par daudz");
    } else {
        println!("{minejums}: pareizi!");
    }
}

fn main() {
    let noslepums = 43;
    parbaudit(50, noslepums);
    parbaudit(25, noslepums);
    parbaudit(37, noslepums);
    parbaudit(44, noslepums);
    parbaudit(43, noslepums);
}
