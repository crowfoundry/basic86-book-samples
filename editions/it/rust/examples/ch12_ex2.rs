fn main() {
    let centesimi = 1330;
    let euro = centesimi / 100;
    let resto = centesimi % 100;
    println!(
        "{} centesimi sono {} euro e {} centesimi.",
        centesimi, euro, resto
    );
}
