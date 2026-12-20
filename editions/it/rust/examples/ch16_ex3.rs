fn main() {
    let piove = true;
    let dorme = false;
    let guinzaglio_in_bocca = true;
    let passeggiata =
        (!piove && !dorme) || guinzaglio_in_bocca;
    println!("Passeggiata: {passeggiata}");
}
