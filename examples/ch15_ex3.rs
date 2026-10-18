fn main() {
    let biscuits = 2;
    let wanted = 3;
    if biscuits >= wanted {
        println!("Enough biscuits for Option.");
    } else {
        let missing = wanted - biscuits;
        println!("Buy {missing} more biscuits.");
    }
}
