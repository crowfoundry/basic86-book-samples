fn main() {
    let mut totalt = 0;
    for dag in 1..=3 {
        let uppatna = dag * 2;
        totalt += uppatna;
        println!(
            "dag {dag}: åt {uppatna}, totalt {totalt}"
        );
    }
}
