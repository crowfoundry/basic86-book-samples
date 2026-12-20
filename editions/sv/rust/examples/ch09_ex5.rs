fn main() {
    let mut vanster = "Laura";
    let mut hoger = "Lina";
    let kopp = vanster;
    vanster = hoger;
    hoger = kopp;
    println!("vänster: {vanster}, höger: {hoger}");
}
