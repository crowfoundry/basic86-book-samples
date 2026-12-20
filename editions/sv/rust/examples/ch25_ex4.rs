fn main() {
    let mut biljett = String::from("Biljett för ");
    let namn = "Laura";
    biljett.push_str(namn);
    let plats = 14;
    println!("{biljett}, plats {plats}");
    biljett.clear();
    println!("Efter clear: [{biljett}] (tom: {})",
        biljett.is_empty());
}
