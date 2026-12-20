fn main() {
    let mut galletas = 20;
    let mut dias = 0;
    loop {
        if galletas < 3 {
            break;
        }
        galletas -= 3;
        dias += 1;
    }
    println!(
        "{dias} días de galletas, sobran {galletas}"
    );
}
