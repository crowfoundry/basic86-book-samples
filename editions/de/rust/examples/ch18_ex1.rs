fn main() {
    let mut kekse = 20;
    let mut tage = 0;
    loop {
        if kekse < 3 {
            break;
        }
        kekse -= 3;
        tage += 1;
    }
    println!(
        "{tage} Tage lang Kekse, {kekse} bleiben übrig"
    );
}
