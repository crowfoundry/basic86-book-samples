fn main() {
    let mut sinistra = "Laura";
    let mut destra = "Lina";
    let tazza = sinistra;
    sinistra = destra;
    destra = tazza;
    println!(
        "sinistra: {sinistra}, destra: {destra}"
    );
}
