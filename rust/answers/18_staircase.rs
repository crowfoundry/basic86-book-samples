fn main() {
    let top = 20;
    let mut step = 0;
    let mut jumps = 0;
    loop {
        step += 3;
        if step == 9 {
            println!("Step 9 is broken, jump again");
            continue;
        }
        jumps += 1;
        if step >= top {
            println!("Top reached on step {step}");
            break;
        }
        println!("Jump {jumps}: step {step}");
    }
    println!("{jumps} jumps");
}
