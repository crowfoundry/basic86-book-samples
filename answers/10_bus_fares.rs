fn main() {
    let adults = 3;
    let children = 5;
    let adult_fare = 120;
    let child_fare = 60;
    let full = adults * adult_fare
        + children * child_fare;
    let group = (adults + children) * 70;
    println!("Full fares: {full} c");
    println!("Group ticket: {group} c");
    println!("Saving: {} c", full - group);
}
