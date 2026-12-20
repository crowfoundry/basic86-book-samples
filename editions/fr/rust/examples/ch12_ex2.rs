fn main() {
    let centimes = 1330;
    let euros = centimes / 100;
    let reliquat = centimes % 100;
    println!(
        "{} centimes font {} euros et {} centimes.",
        centimes, euros, reliquat
    );
}
