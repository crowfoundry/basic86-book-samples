fn main() {
    let regnar = true;
    let blasigt = false;
    let temperatur = 6;
    let option_vaken = true;
    if !option_vaken {
        println!("Låt honom sova.");
    } else if regnar && blasigt {
        println!("Kort promenad runt kvarteret.");
    } else if regnar || temperatur < 5 {
        println!(
            "Promenad med paraply och regnjacka."
        );
    } else {
        println!("Lång promenad till parken.");
    }
    let bra_dag =
        !regnar && !blasigt && temperatur >= 10;
    println!("Bra dag för stranden: {bra_dag}");
}
