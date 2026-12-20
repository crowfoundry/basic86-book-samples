// Prints the club's star banner.
// width is the number of stars across the banner.
fn banner(width: i32) {
    for _ in 0..width {
        print!("*");
    }
    println!(); /* end the line */
}

fn main() {
    banner(9); // 9 fits the club window
    // switched off: too wide for the ZM-801 screen
    // banner(80);
}
