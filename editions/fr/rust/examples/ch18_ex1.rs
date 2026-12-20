fn main() {
    let mut biscuits = 20;
    let mut jours = 0;
    loop {
        if biscuits < 3 {
            break;
        }
        biscuits -= 3;
        jours += 1;
    }
    println!(
        "{jours} jours de biscuits, {biscuits} en trop"
    );
}
