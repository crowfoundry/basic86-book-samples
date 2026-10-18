fn main() {
    let mut day = 1;
    let mut biscuits = 10;
    while biscuits >= 3 {
        biscuits -= 3;
        println!("Day {day}: {biscuits} left");
        day += 1;
    }
}
