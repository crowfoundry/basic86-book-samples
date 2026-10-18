fn main() {
    let cents = 1330;
    let euros = cents / 100;
    let rest = cents % 100;
    println!("{} cents is {} euros and {} cents.",
        cents, euros, rest);
}
