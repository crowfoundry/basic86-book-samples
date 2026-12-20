fn ropa(text: String) {
    println!("{text}!!!");
}

fn main() {
    let namn = String::from("Option");
    ropa(namn.clone());
    println!("{namn} är kvar.");
}
