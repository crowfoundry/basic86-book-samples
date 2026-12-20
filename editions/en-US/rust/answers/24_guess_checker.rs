fn check(guess: i32, secret: i32) {
    if guess < secret {
        println!("{guess}: too low");
    } else if guess > secret {
        println!("{guess}: too high");
    } else {
        println!("{guess}: correct!");
    }
}

fn main() {
    let secret = 43;
    check(50, secret);
    check(25, secret);
    check(37, secret);
    check(44, secret);
    check(43, secret);
}
