fn main() {
    let mut links = "Laura";
    let mut rechts = "Lina";
    let tasse = links;
    links = rechts;
    rechts = tasse;
    println!("links: {links}, rechts: {rechts}");
}
