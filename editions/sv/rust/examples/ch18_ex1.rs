fn main() {
    let mut kex = 20;
    let mut dagar = 0;
    loop {
        if kex < 3 {
            break;
        }
        kex -= 3;
        dagar += 1;
    }
    println!(
        "{dagar} dagar med kex, {kex} blir över"
    );
}
