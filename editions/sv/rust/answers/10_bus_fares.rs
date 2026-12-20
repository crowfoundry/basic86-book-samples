fn main() {
    let vuxna = 3;
    let barn = 5;
    let vuxenbiljett = 120;
    let barnbiljett = 60;
    let full = vuxna * vuxenbiljett
        + barn * barnbiljett;
    let grupp = (vuxna + barn) * 70;
    println!("Vanliga biljetter: {full} c");
    println!("Gruppbiljett: {grupp} c");
    println!("Ni sparar: {} c", full - grupp);
}
