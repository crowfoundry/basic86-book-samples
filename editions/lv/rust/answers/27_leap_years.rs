fn ir_garais_gads(gads: i32) -> bool {
    (gads % 4 == 0 && gads % 100 != 0)
        || gads % 400 == 0
}

fn main() {
    let mut skaits = 0;
    for gads in 1984..=2028 {
        if ir_garais_gads(gads) {
            print!("{gads} ");
            skaits += 1;
        }
    }
    println!();
    println!("Garo gadu skaits: {skaits}");
}
