fn main() {
    let mut links = "Laura";
    let mut rechts = "Oskar";
    println!("Vorher: {links} | {rechts}");
    let reserve = links;
    links = rechts;
    rechts = reserve;
    println!("Nachher: {links} | {rechts}");
}
