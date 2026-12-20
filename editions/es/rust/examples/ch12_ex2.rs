fn main() {
    let centimos = 1330;
    let euros = centimos / 100;
    let resto = centimos % 100;
    println!("{} céntimos son {} euros y {} céntimos.",
        centimos, euros, resto);
}
