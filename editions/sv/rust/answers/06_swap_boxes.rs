fn main() {
    let mut vanster = "Laura";
    let mut hoger = "Oskar";
    println!("Före: {vanster} | {hoger}");
    let reserv = vanster;
    vanster = hoger;
    hoger = reserv;
    println!("Efter: {vanster} | {hoger}");
}
