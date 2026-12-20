fn main() {
    let wort = String::from("Option tobt los");
    let mut anzahl = 0;
    for c in wort.chars() {
        if c == 'o' {
            anzahl += 1;
        }
    }
    println!("Das o kommt {anzahl}-mal vor.");
}
