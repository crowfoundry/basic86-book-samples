fn main() {
    let mut biscuits = 10;
    let per_day = 3;
    let mut day = 1;
    while biscuits >= per_day {
        biscuits -= per_day;
        println!("Day {day}: {biscuits} left");
        day += 1;
    }
    println!(
        "Option has {} biscuits for the weekend.",
        biscuits
    );
}
