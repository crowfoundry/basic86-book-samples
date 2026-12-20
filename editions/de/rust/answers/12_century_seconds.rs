fn main() {
    let sekunden_pro_jahr: i64 = 365 * 24 * 60 * 60;
    let jahrhundert: i64 = sekunden_pro_jahr * 100;
    println!("Ein Jahr: {sekunden_pro_jahr} Sekunden");
    println!(
        "Ein Jahrhundert: {jahrhundert} Sekunden"
    );
}
