fn main() {
    let centi = 1330;
    let eiro = centi / 100;
    let parpalikums = centi % 100;
    println!("{} centi ir {} eiro un {} centi.",
        centi, eiro, parpalikums);
}
