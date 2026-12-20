fn main() {
    let mut sinistra = "Laura";
    let mut destra = "Oskar";
    println!("Prima: {sinistra} | {destra}");
    let riserva = sinistra;
    sinistra = destra;
    destra = riserva;
    println!("Dopo: {sinistra} | {destra}");
}
