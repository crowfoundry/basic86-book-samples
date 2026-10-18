fn biscuits_for(day: i32) -> i32 {
    if day == 6 || day == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut week = 0;
    for day in 1..=7 {
        week += biscuits_for(day);
    }
    println!("Biscuits in one week: {week}");
}
