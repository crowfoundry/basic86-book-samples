fn kekse_fuer(tag: i32) -> i32 {
    if tag == 6 || tag == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut woche = 0;
    for tag in 1..=7 {
        woche += kekse_fuer(tag);
    }
    println!("Kekse in einer Woche: {woche}");
}
