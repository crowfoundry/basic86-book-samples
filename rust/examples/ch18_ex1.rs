fn main() {
    let mut biscuits = 20;
    let mut days = 0;
    loop {
        if biscuits < 3 {
            break;
        }
        biscuits -= 3;
        days += 1;
    }
    println!(
        "{days} days of biscuits, {biscuits} left over"
    );
}
