fn main() {
    let regnar = true;
    let sover = false;
    let koppel_i_munnen = true;
    let promenad = (!regnar && !sover)
        || koppel_i_munnen;
    println!("Promenad: {promenad}");
}
