fn kruege_noetig(
    becher: i32,
    becher_pro_krug: i32,
) -> i32 {
    // aufrunden: auch ein halber Krug muss
    // angerührt werden
    (becher + becher_pro_krug - 1) / becher_pro_krug
}

fn main() {
    let letztes_jahr = 42;
    let dieses_jahr =
        letztes_jahr + (letztes_jahr + 3) / 4;
    println!("Erwartete Becher: {dieses_jahr}");
    println!("Krüge anrühren: {}",
        kruege_noetig(dieses_jahr, 8));
}
