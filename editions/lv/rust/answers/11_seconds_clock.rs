fn main() {
    let kopa = 100000;
    let dienas = kopa / 86400;
    let stundas = kopa % 86400 / 3600;
    let minutes = kopa % 3600 / 60;
    let sekundes = kopa % 60;
    println!("{kopa} sekundes ir");
    println!(
        "dienas: {}, st.: {}, min.: {}, sek.: {}",
        dienas, stundas, minutes, sekundes
    );
}
