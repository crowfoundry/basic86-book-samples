fn biscotti_per(giorno: i32) -> i32 {
    if giorno == 6 || giorno == 7 {
        return 4;
    }
    2
}

fn main() {
    let mut settimana = 0;
    for giorno in 1..=7 {
        settimana += biscotti_per(giorno);
    }
    println!("Biscotti in una settimana: {settimana}");
}
