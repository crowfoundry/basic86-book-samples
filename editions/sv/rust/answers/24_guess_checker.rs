fn kolla(gissning: i32, hemligt: i32) {
    if gissning < hemligt {
        println!("{gissning}: för lågt");
    } else if gissning > hemligt {
        println!("{gissning}: för högt");
    } else {
        println!("{gissning}: rätt!");
    }
}

fn main() {
    let hemligt = 43;
    kolla(50, hemligt);
    kolla(25, hemligt);
    kolla(37, hemligt);
    kolla(44, hemligt);
    kolla(43, hemligt);
}
