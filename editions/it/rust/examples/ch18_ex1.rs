fn main() {
    let mut biscotti = 20;
    let mut giorni = 0;
    loop {
        if biscotti < 3 {
            break;
        }
        biscotti -= 3;
        giorni += 1;
    }
    println!(
        "{giorni} giorni, avanzano {biscotti} biscotti"
    );
}
