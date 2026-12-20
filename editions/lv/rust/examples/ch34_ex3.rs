fn main() {
    let mut kopa = 0;
    for diena in 1..=3 {
        let apests = diena * 2;
        kopa += apests;
        println!(
            "{}. diena: apēda {}, kopā {}",
            diena, apests, kopa
        );
    }
}
