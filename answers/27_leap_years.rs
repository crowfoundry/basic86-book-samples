fn is_leap(year: i32) -> bool {
    (year % 4 == 0 && year % 100 != 0)
        || year % 400 == 0
}

fn main() {
    let mut count = 0;
    for year in 1984..=2028 {
        if is_leap(year) {
            print!("{year} ");
            count += 1;
        }
    }
    println!();
    println!("{count} leap years");
}
